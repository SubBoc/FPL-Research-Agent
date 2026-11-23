"""One-time, no-deletion layout migration; the manifest preserves old paths.

The current app, raw inputs and recorded evidence are not rewritten. Mutable
documentation has relative links rebased, and one regression fixture path moves.
"""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import posixpath
import re
import subprocess

ROOT = Path(__file__).resolve().parents[2]
MOVES = (
    ('submission/analysis.md', 'ANALYSIS.md'),
    ('submission/error_analysis.md', 'ERROR_ANALYSIS.md'),
    ('submission/reflection.md', 'REFLECTION.md'),
    ('submission', 'appendix/submission'),
    ('agent_spec.md', 'app/agent_spec.md'),
    ('requirements-verification.txt', 'verification/requirements.txt'),
    ('archive', 'appendix/archive'),
    ('versions', 'appendix/versions'),
    ('results/search_agent/v1', 'appendix/results/search_agent/v1'),
    ('results/search_agent/v2', 'appendix/results/search_agent/v2'),
    ('results/search_agent/shared', 'appendix/results/search_agent/shared'),
    ('results/search_agent/version_manifest.json', 'appendix/results/search_agent/version_manifest.json'),
    ('results/submission', 'appendix/results/submission'),
    ('verification/v1', 'appendix/verification/v1'),
    ('verification/v2', 'appendix/verification/v2'),
    ('verification/shared/check_archive.py', 'appendix/verification/shared/check_archive.py'),
)
MUTABLE = {
    '.gitattributes', 'AGENTS.md', 'README.md', 'agent_spec.md', 'data/README.md',
    'versions/README.md', 'results/search_agent/README.md', 'results/submission/README.md',
    'verification/README.md', 'verification/v3/README.md',
    'verification/shared/audit_submission.py', 'app/test_snapshot_regression.py',
}


def relocated(name):
    for old, new in MOVES:
        if name == old or name.startswith(old + '/'):
            return new + name[len(old):]
    return name


def main():
    manifest_file = ROOT / 'appendix/relocation_manifest.json'
    if manifest_file.exists():
        raise ValueError('This one-time migration already has a manifest; refusing to repeat it')
    status = subprocess.check_output(['git', 'status', '--porcelain', '--untracked-files=no'], cwd=ROOT, text=True)
    if status.strip():
        raise ValueError('Tracked files must be clean before recording the baseline')
    tracked = subprocess.check_output(['git', 'ls-files', '-z'], cwd=ROOT).decode('utf-8').split('\0')
    source_commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    source_blobs = {}
    for record in subprocess.check_output(['git', 'ls-tree', '-rz', source_commit], cwd=ROOT).split(b'\0'):
        if record:
            metadata, name = record.split(b'\t', 1)
            source_blobs[name.decode('utf-8')] = metadata.split()[2].decode('ascii')
    files = []
    for name in tracked:
        if not name:
            continue
        file = ROOT / name
        files.append({
            'original_path': name, 'current_path': relocated(name),
            'sha256_before': hashlib.sha256(file.read_bytes()).hexdigest(),
            'source_git_blob': source_blobs[name],
            'content_policy': ('navigation_or_verifier_updates_allowed' if name in MUTABLE or name.startswith('submission/')
                               else 'preserve_exact_bytes'),
        })
    manifest = {
        'producer': 'appendix/maintenance/reorganize_submission.py',
        'source_commit': source_commit,
        'git_line_endings': 'Preservation accepts original working bytes or the original committed blob; archive manifests also check exact pinned SHA-256 values.',
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'purpose': 'No-deletion reorganisation for assessment; runtime remains V3.',
        'files': files, 'planned_moves': [list(pair) for pair in MOVES], 'completed_moves': [],
    }
    manifest_file.parent.mkdir(parents=True, exist_ok=True)

    def save():
        manifest_file.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')

    save()
    for original, current in MOVES:
        source, destination = (ROOT / original).resolve(), (ROOT / current).resolve()
        # Validate the final absolute targets before moving a file or directory.
        if (source == ROOT or destination == ROOT or not source.is_relative_to(ROOT)
                or not destination.is_relative_to(ROOT) or not source.exists() or destination.exists()):
            raise ValueError('Unsafe or conflicting move: ' + original + ' -> ' + current)
        destination.parent.mkdir(parents=True, exist_ok=True)
        source.rename(destination)
        manifest['completed_moves'].append([original, current])
        save()
        print('Moved ' + original + ' -> ' + current, flush=True)
    for item in files:
        if item['content_policy'] == 'preserve_exact_bytes' or not item['original_path'].endswith('.md'):
            continue
        file = ROOT / item['current_path']
        text = file.read_text(encoding='utf-8')

        def rebase(match):
            link = match.group(2)
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', link) or link.startswith('#'):
                return match.group(0)
            target, separator, fragment = link.partition('#')
            absolute = posixpath.normpath(posixpath.join(posixpath.dirname(item['original_path']), target))
            if absolute.startswith('../'):
                return match.group(0)
            new_target = relocated(absolute)
            relative = posixpath.relpath(new_target, posixpath.dirname(item['current_path']) or '.')
            return match.group(1) + relative + (separator + fragment if separator else '') + ')'

        text = re.sub(r'(!?\[[^\]]*\]\()([^)]+)\)', rebase, text)
        file.write_text(text, encoding='utf-8')
    test = ROOT / 'app/test_snapshot_regression.py'
    text = test.read_text(encoding='utf-8')
    old = "ROOT/'results/search_agent/v1/traces/"
    if text.count(old) != 1:
        raise ValueError('Unexpected regression fixture path')
    test.write_text(text.replace(old, "ROOT/'appendix/results/search_agent/v1/traces/"), encoding='utf-8')
    missing, changed = [], []
    for item in files:
        file = ROOT / item['current_path']
        if not file.is_file():
            missing.append(item['original_path'])
        elif item['content_policy'] == 'preserve_exact_bytes' and hashlib.sha256(file.read_bytes()).hexdigest() != item['sha256_before']:
            changed.append(item['original_path'])
    if missing or changed:
        raise ValueError({'missing_original_files': missing, 'changed_frozen_files': changed})
    lines = [
        '# Relocated file index', '',
        'Every file tracked before this cleanup is mapped below. Historical records',
        'retain their original text and paths; use this table to resolve an old path.', '',
        '| Original path | Current file |', '| --- | --- |',
    ]
    for item in files:
        relative = os.path.relpath(ROOT / item['current_path'], ROOT / 'appendix').replace('\\', '/')
        lines.append('| ' + item['original_path'] + ' | [' + item['current_path'] + '](<' + relative + '>) |')
    (ROOT / 'appendix/FILE_INDEX.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    manifest['migration_completed'] = True
    manifest['original_file_count'] = len(files)
    manifest['moved_file_count'] = sum(item['original_path'] != item['current_path'] for item in files)
    manifest['missing_original_files'] = missing
    manifest['changed_frozen_files'] = changed
    save()
    print('All original files accounted for; raw data, app runtime and recorded evidence preserved.', flush=True)


if __name__ == '__main__':
    main()
