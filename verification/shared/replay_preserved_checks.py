"""Run frozen legacy checks in their original layout, leaving records intact."""
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import uuid

from layout_support import ROOT, content_preserved, load_manifest, mapped_path


def main():
    # Read the definitions before a restored check loads FPL data.
    json.loads((ROOT / 'fpl_data_taxonomy.json').read_text(encoding='utf-8'))
    manifest = load_manifest()
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ-') + uuid.uuid4().hex[:8]
    output = ROOT / 'results/repository_cleanup' / ('legacy-' + stamp)
    output.mkdir(parents=True, exist_ok=False)
    report = {
        'producer': 'verification/shared/replay_preserved_checks.py',
        'source_commit': manifest['source_commit'], 'checks': [],
        'interpretation': 'Restored legacy runtime comparisons; no new owner verification or repair of historical failures.',
    }
    environment = dict(os.environ, PYTHONIOENCODING='utf-8', PYTHONUTF8='1')
    try:
        with tempfile.TemporaryDirectory(prefix='touchline-preserved-layout-') as directory:
            restored = Path(directory).resolve()
            if not restored.is_relative_to(Path(tempfile.gettempdir()).resolve()):
                raise ValueError('Unexpected temporary restoration directory')
            for item in manifest['files']:
                if item['content_policy'] != 'preserve_exact_bytes':
                    continue
                source = mapped_path(item)
                target = (restored / item['original_path']).resolve()
                if not target.is_relative_to(restored) or not content_preserved(item, source):
                    raise ValueError('Unsafe or changed preserved file: ' + item['original_path'])
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
            commands = (
                ('archive_runtime', 'verification/shared/check_archive.py'),
                ('v1_raw_recomputation', 'verification/v1/01_check_agent_season_points.py'),
            )
            for name, script in commands:
                command = [sys.executable, '-X', 'utf8', script]
                completed = subprocess.run(command, cwd=restored, env=environment,
                                           capture_output=True, encoding='utf-8', errors='replace', timeout=180)
                (output / (name + '.txt')).write_text(completed.stdout + '\nSTDERR:\n' + completed.stderr, encoding='utf-8')
                report['checks'].append({'name': name, 'command': command, 'exit_code': completed.returncode})
                if completed.returncode:
                    raise RuntimeError(name + ' failed; see its new log')
                if name == 'archive_runtime':
                    generated = restored / 'results/search_agent/shared/verification/archive_check.json'
                    archive_report = json.loads(generated.read_text(encoding='utf-8'))
                    if not archive_report.get('historical_statuses_unchanged'):
                        raise ValueError('Legacy historical outcomes changed')
                    shutil.copy2(generated, output / 'archive_check.json')
                    report['historical_statuses_unchanged'] = archive_report['historical_statuses_unchanged']
                    report['preexisting_nonpassing_historical_statuses'] = archive_report['preexisting_nonpassing_historical_statuses']
                else:
                    owner = restored / 'results/search_agent/v1/verification/001_human_verification_stdout.txt'
                    saved = owner.read_text(encoding='utf-8')
                    marker = re.search(r'(?m)^Loaded [\d,]+ fixture rows\s*$', saved)
                    if not marker:
                        raise ValueError('Owner transcript has no identifiable start of console output')
                    expected_output = saved[marker.start():]
                    match = completed.stdout.split() == expected_output.split()
                    report['v1_comparison_reference'] = {
                        'source': 'results/search_agent/v1/verification/001_human_verification_stdout.txt',
                        'frame': 'Console output beginning at the Loaded fixture-row line; introductory provenance note excluded.',
                        'normalisation': 'Whitespace only; all recorded row counts and ranked table values compared.',
                    }
                    report['v1_output_matches_original_owner_record'] = match
                    if not match:
                        raise ValueError('Restored V1 output differs from the original owner record')
                print('PASS: preserved ' + name, flush=True)
            report['status'] = 'PASS'
    except Exception as exc:
        report.update(status='FAIL', error=f'{type(exc).__name__}: {exc}')
    (output / 'report.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('Legacy replay: ' + str((output / 'report.json').relative_to(ROOT)), flush=True)
    return 0 if report['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
