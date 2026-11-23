"""Resolve preserved files in the submission layout without rewriting evidence."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load_manifest():
    return json.loads((ROOT / 'appendix/relocation_manifest.json').read_text(encoding='utf-8'))


def mapped_path(item):
    file = (ROOT / item['current_path']).resolve()
    if not file.is_relative_to(ROOT):
        raise ValueError('Relocation path escapes the repository')
    return file


def content_preserved(item, file):
    content = file.read_bytes()
    if hashlib.sha256(content).hexdigest() == item['sha256_before']:
        return True
    # Git may store LF while a Windows checkout uses CRLF. Compare against the
    # original committed blob as well as the exact working bytes captured then.
    blob = b'blob ' + str(len(content)).encode('ascii') + b'\0' + content
    return hashlib.sha1(blob).hexdigest() == item.get('source_git_blob')


def preservation_outcome():
    manifest = load_manifest()
    missing, changed, runtime_changed = [], [], []
    for item in manifest['files']:
        file = mapped_path(item)
        if not file.is_file():
            missing.append(item['original_path'])
            continue
        if item['content_policy'] == 'preserve_exact_bytes' and not content_preserved(item, file):
            changed.append(item['original_path'])
        original = item['original_path']
        if original.startswith('app/') and not Path(original).name.startswith('test_'):
            if not content_preserved(item, file):
                runtime_changed.append(original)
    return {
        'source_commit': manifest['source_commit'],
        'original_file_count': len(manifest['files']),
        'missing_original_files': missing, 'changed_preserved_files': changed,
        'changed_runtime_files': runtime_changed,
        'all_original_files_present': not missing,
        'preserved_content_matches': not changed,
        'runtime_unchanged': not runtime_changed,
    }
