"""Verify a git-archive ZIP matches HEAD and starts without the source checkout.

Use: python verification/shared/check_submission_zip.py PATH_TO_ZIP
The ZIP may still contain draft personal documents; this is a packaging check.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('zip_path', type=Path)
    arguments = parser.parse_args()
    package = arguments.zip_path.resolve()
    expected = {}
    tree = subprocess.check_output(['git', 'ls-tree', '-rz', 'HEAD'], cwd=ROOT)
    for entry in tree.split(b'\0'):
        if not entry:
            continue
        metadata, name = entry.split(b'\t', 1)
        mode, kind, sha = metadata.split()
        if kind != b'blob':
            raise ValueError('Unexpected non-file Git entry')
        expected[name.decode('utf-8')] = sha.decode('ascii')
    with zipfile.ZipFile(package) as archive:
        if archive.testzip() is not None:
            raise ValueError('Corrupt ZIP member')
        files = [name for name in archive.namelist() if not name.endswith('/')]
        if set(files) != set(expected) or len(files) != len(set(files)):
            raise ValueError('ZIP file inventory differs from HEAD')
        for name in files:
            content = archive.read(name)
            blob = b'blob ' + str(len(content)).encode('ascii') + b'\0' + content
            if hashlib.sha1(blob).hexdigest() != expected[name]:
                raise ValueError('Committed bytes differ: ' + name +
                                 '; export with git -c core.autocrlf=false archive')
        with tempfile.TemporaryDirectory(prefix='touchline-zip-check-') as temporary:
            target = Path(temporary).resolve()
            # Verify final absolute cleanup target and every extracted member.
            if not target.is_relative_to(Path(tempfile.gettempdir()).resolve()):
                raise ValueError('Unexpected temporary workspace location')
            for name in archive.namelist():
                if not (target / name).resolve().is_relative_to(target):
                    raise ValueError('ZIP member escapes extraction directory')
            archive.extractall(target)
            process = subprocess.run([sys.executable, '-X', 'utf8', 'app/serve.py', '--check'],
                                     cwd=target, capture_output=True, encoding='utf-8',
                                     env=dict(os.environ, PYTHONUTF8='1', PYTHONIOENCODING='utf-8'),
                                     timeout=60)
            if process.returncode:
                raise RuntimeError(process.stdout + process.stderr)
            print(process.stdout.strip())
    print(json.dumps({
        'producer': 'verification/shared/check_submission_zip.py',
        'commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'zip': str(package), 'all_committed_file_bytes_match': True,
        'standalone_preflight': 'PASS',
        'sha256': hashlib.sha256(package.read_bytes()).hexdigest(),
        'note': 'Packaging check only; personal writing and final owner checks remain separate.',
    }, indent=2))


if __name__ == '__main__':
    main()
