"""Record local submission checks without model calls or replacing old evidence.

Run with Python and the optional pinned verification requirements installed.
Draft documents remain incomplete even when code and file checks pass.
"""
from datetime import datetime, timezone
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import uuid


ROOT = Path(__file__).resolve().parents[2]
DOCUMENTS = (
    'README.md', 'submission/README.md', 'submission/requirements.md',
    'submission/analysis.md', 'submission/error_analysis.md',
    'submission/reflection.md', 'submission/reflection_questions.md',
    'submission/final_checks.md', 'results/submission/README.md',
)


def digest(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def main():
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ-') + uuid.uuid4().hex[:8]
    destination = ROOT / 'results/submission' / stamp
    destination.mkdir(parents=True, exist_ok=False)
    environment = dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8')
    report = {
        'producer': 'verification/shared/audit_submission.py',
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'scope': 'Code and submission structure; no hosted-model calls or new human verification.',
        'python': sys.version,
        'interpreter': sys.executable,
        'prototype_version': json.loads((ROOT / 'app/version.json').read_text(encoding='utf-8')),
        'checks': [],
    }
    raw_before = {str(p.relative_to(ROOT)): digest(p) for p in sorted((ROOT / 'data/raw').glob('*.csv'))}
    previous_verifier = ROOT / 'results/search_agent/v3/verification/raw_recomputation.json'
    previous_digest = digest(previous_verifier)

    def check(name, condition, **details):
        report['checks'].append({'name': name, 'status': 'PASS' if condition else 'FAIL', **details})
        print(f"[{'PASS' if condition else 'FAIL'}] {name}", flush=True)

    def command(name, arguments, cwd=ROOT):
        try:
            process = subprocess.run(arguments, cwd=cwd, env=environment,
                                     capture_output=True, encoding='utf-8', errors='replace', timeout=120)
            log = process.stdout + '\nSTDERR:\n' + process.stderr
            (destination / (name + '.txt')).write_text(log, encoding='utf-8')
            check(name, process.returncode == 0, command=arguments,
                  exit_code=process.returncode, log=name + '.txt')
            return process.returncode == 0
        except (OSError, subprocess.TimeoutExpired) as exc:
            check(name, False, command=arguments, error=str(exc))
            return False

    try:
        head = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=ROOT,
                              capture_output=True, text=True, check=True).stdout.strip()
        status = subprocess.run(['git', 'status', '--short'], cwd=ROOT,
                                capture_output=True, text=True, check=True).stdout
        report.update(source_commit=head, working_tree_at_start=status)
        report['raw_sha256_before'] = raw_before
        # Read the taxonomy before any subprocess loads or analyses FPL rows.
        taxonomy = json.loads((ROOT / 'fpl_data_taxonomy.json').read_text(encoding='utf-8'))
        report['taxonomy_version'] = taxonomy['taxonomy_version']
        missing = [name for name in DOCUMENTS if not (ROOT / name).is_file()]
        check('submission_files_present', not missing, missing=missing)
        broken = []
        for name in DOCUMENTS:
            if not (ROOT / name).is_file():
                continue
            text = (ROOT / name).read_text(encoding='utf-8')
            for link in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', text):
                if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', link) or link.startswith('#'):
                    continue
                target = (ROOT / name).parent / link.split('#', 1)[0].strip('<>')
                target = target.resolve()
                if not target.is_relative_to(ROOT) or not target.exists():
                    broken.append({'document': name, 'target': link})
        check('submission_links_resolve', not broken, broken=broken)

        fingerprints = []
        for manifest_file in sorted((ROOT / 'archive').rglob('manifest.json')):
            manifest = json.loads(manifest_file.read_text(encoding='utf-8'))
            for item in manifest['files']:
                archived = (ROOT / item['archived_path']).resolve()
                match = (archived.is_relative_to(ROOT / 'archive') and archived.is_file()
                         and digest(archived) == item['sha256'])
                fingerprints.append({'path': item['archived_path'], 'matches': match})
        check('archived_source_fingerprints', bool(fingerprints) and all(x['matches'] for x in fingerprints),
              file_count=len(fingerprints), mismatches=[x for x in fingerprints if not x['matches']])

        raw_git = []
        for name, working_hash in raw_before.items():
            original = subprocess.run(['git', 'show', 'HEAD:' + Path(name).as_posix()],
                                      cwd=ROOT, capture_output=True, check=True).stdout
            raw_git.append({'path': name, 'sha256': working_hash,
                            'matches_head': hashlib.sha256(original).hexdigest() == working_hash})
        check('raw_files_match_git_head', bool(raw_git) and all(x['matches_head'] for x in raw_git), files=raw_git)

        command('app_preflight', [sys.executable, '-X', 'utf8', 'app/serve.py', '--check'])
        command('app_unit_tests', [sys.executable, '-X', 'utf8', '-m', 'unittest',
                                   'discover', '-s', 'app', '-p', 'test_*.py'])
        node = shutil.which('node')
        if node:
            command('frontend_syntax', [node, '--check', 'app/web/app.js'])
        else:
            check('frontend_syntax', False, error='Node.js not found')

        try:
            pandas_version = importlib.metadata.version('pandas')
        except importlib.metadata.PackageNotFoundError:
            pandas_version = None
        report['pandas'] = pandas_version
        check('pinned_verification_dependency', pandas_version == '3.0.1',
              expected='3.0.1', observed=pandas_version, source='requirements-verification.txt')
        if pandas_version:
            with tempfile.TemporaryDirectory(prefix='touchline-submission-') as temporary:
                isolated = Path(temporary).resolve()
                # Verify the final absolute directory before TemporaryDirectory's recursive cleanup.
                if not isolated.is_relative_to(Path(tempfile.gettempdir()).resolve()):
                    raise ValueError('Temporary workspace escapes the intended temp directory')
                shutil.copytree(ROOT / 'app', isolated / 'app', ignore=shutil.ignore_patterns('__pycache__'))
                (isolated / 'data/raw').mkdir(parents=True)
                source = json.loads((ROOT / 'app/config.json').read_text(encoding='utf-8'))['source_csv']
                source_file = (ROOT / source).resolve()
                if not source_file.is_relative_to(ROOT / 'data/raw'):
                    raise ValueError('Configured input is outside data/raw')
                shutil.copy2(source_file, isolated / source)
                shutil.copy2(ROOT / 'fpl_data_taxonomy.json', isolated / 'fpl_data_taxonomy.json')
                (isolated / 'verification/v3').mkdir(parents=True)
                verifier = 'verification/v3/check_intervals.py'
                shutil.copy2(ROOT / verifier, isolated / verifier)
                passed = command('raw_interval_recomputation', [sys.executable, '-X', 'utf8', verifier], cwd=isolated)
                generated = isolated / 'results/search_agent/v3/verification/raw_recomputation.json'
                if passed and generated.is_file():
                    shutil.copy2(generated, destination / 'raw_recomputation.json')
                    raw_report = json.loads(generated.read_text(encoding='utf-8'))
                    cases = raw_report.get('cases', [])
                    check('raw_recomputation_cases', bool(cases) and all(x.get('status') == 'PASS' for x in cases)
                          and raw_report.get('status') == 'PASS', case_count=len(cases),
                          producer=verifier, report='raw_recomputation.json')
        else:
            check('raw_interval_recomputation', False, error='Install requirements-verification.txt')
    except Exception as exc:
        check('audit_execution', False, error=f'{type(exc).__name__}: {exc}')
    finally:
        raw_after = {str(p.relative_to(ROOT)): digest(p) for p in sorted((ROOT / 'data/raw').glob('*.csv'))}
        check('raw_files_unchanged_by_audit', raw_before == raw_after, sha256_after=raw_after)
        check('earlier_verification_report_unchanged', digest(previous_verifier) == previous_digest)
        drafts = []
        for name in ('submission/error_analysis.md', 'submission/reflection.md'):
            body = (ROOT / name).read_text(encoding='utf-8') if (ROOT / name).exists() else ''
            if not body or 'AWAITING OWNER WRITING' in body:
                drafts.append(name)
        report['personal_documents'] = {
            'status': 'INCOMPLETE' if drafts else 'OWNER_REVIEW_REQUIRED', 'drafts': drafts,
            'note': 'File presence and marker checks cannot grade writing or establish personal authorship.',
        }
        report['code_and_structure_status'] = ('PASS' if report['checks'] and
                                              all(c['status'] == 'PASS' for c in report['checks']) else 'FAIL')
        report['submission_readiness'] = 'INCOMPLETE_PENDING_OWNER_WORK'
        report['pending_owner_work'] = [
            'Complete and review error analysis and one-page reflection.',
            'Record owner verification of a current headline and fresh-session comparison.',
            'Freeze and execute final cases before claiming held-out performance.',
            'Confirm GitHub access for marker; export final matching committed ZIP for Blackboard.',
        ]
        (destination / 'audit.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('Report: ' + str((destination / 'audit.json').relative_to(ROOT)), flush=True)
        print('Code/structure: ' + report['code_and_structure_status'], flush=True)
        print('Submission: ' + report['submission_readiness'], flush=True)
    return 0 if report['code_and_structure_status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
