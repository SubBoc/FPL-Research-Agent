"""Verify archived bytes and reproduce the old checks in an isolated directory.

Requires the optional verification requirements and Node.js for the old frontend check. Never rewrites raw files or
the archived study's original outputs; saves a new cleanup-check report.
"""
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]


def main():
    manifest = json.loads((ROOT/'archive/manifest.json').read_text(encoding='utf-8'))
    checked_manifests=[]
    for manifest_file in sorted((ROOT/'archive').rglob('manifest.json')):
        frozen=json.loads(manifest_file.read_text(encoding='utf-8'))
        for item in frozen['files']:
            path=(ROOT/item['archived_path']).resolve()
            if not path.is_relative_to(ROOT/'archive') or hashlib.sha256(path.read_bytes()).hexdigest()!=item['sha256']:
                raise ValueError('Archive fingerprint mismatch: '+item['archived_path'])
        checked_manifests.append(str(manifest_file.relative_to(ROOT)))
    report = {'producer':'verification/shared/check_archive.py',
              'source_commit':manifest['source_commit'], 'archive_hashes_match':True, 'checked_manifests':checked_manifests,
              'preserved_history_cutoff_gw':19,'checks':[]}
    with tempfile.TemporaryDirectory(prefix='touchline-archive-') as folder:
        restored = Path(folder).resolve()
        if not restored.is_relative_to(Path(tempfile.gettempdir()).resolve()):
            raise ValueError('Unexpected temporary export location')
        for item in manifest['files']:
            source = (ROOT/item['archived_path']).resolve()
            target = (restored/item['original_path']).resolve()
            if not source.is_relative_to(ROOT/'archive') or not target.is_relative_to(restored):
                raise ValueError('Archive manifest path escapes its directory')
            if hashlib.sha256(source.read_bytes()).hexdigest()!=item['sha256']:
                raise ValueError(f'Archive fingerprint changed: {source.name}')
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source,target)
        for source in (ROOT/'data/raw').glob('*.csv'):
            target = restored/'data/raw'/source.name
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source,target)
        shutil.copy2(ROOT/'fpl_data_taxonomy.json',restored/'fpl_data_taxonomy.json')
        def statuses():
            with (restored/'results/10_verification_table.csv').open(encoding='utf-8') as stream:
                return {row['check_id']:row['status'] for row in csv.DictReader(stream)}
        baseline = statuses()
        commands = [[sys.executable,'src/10_checks.py'],
                    [sys.executable,'demo/prepare_demo.py','--check'],
                    [sys.executable,'demo/serve_demo.py','--check'],
                    ['node','demo/test_frontend.cjs']]
        environment = dict(os.environ,PYTHONIOENCODING='utf-8',PYTHONUTF8='1')
        for command in commands:
            completed = subprocess.run(command,cwd=restored,env=environment,
                                       capture_output=True,encoding='utf-8',errors='replace',timeout=90)
            if completed.returncode:
                raise RuntimeError(completed.stdout[-3000:]+completed.stderr[-3000:])
            report['checks'].append({'command':command[1:],'exit_code':completed.returncode})
            print(f'Completed archive check: {command[1:]}',flush=True)
        observed = statuses()
        if baseline!=observed:
            raise AssertionError('Archived historical check statuses changed')
        report['historical_statuses_unchanged']=True
        report['preexisting_nonpassing_historical_statuses']={
            key:value for key,value in observed.items() if value not in ('GREEN','VERIFIED')}
    report['interpretation']='Archive integrity and runtime regression checks; not a new human verification or a fix for prior agent failures.'
    output = ROOT/'results/search_agent/shared/verification/archive_check.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(
        json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print('Archive fingerprints and historical statuses match the preserved baseline.')


if __name__=='__main__':
    main()
