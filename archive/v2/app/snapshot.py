"""Read the preserved research snapshot without loading the transfer demo."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_snapshot():
    taxonomy = json.loads((ROOT / 'fpl_data_taxonomy.json').read_text(encoding='utf-8'))
    config = json.loads((ROOT / 'app/config.json').read_text(encoding='utf-8'))
    for relative, expected in config['file_sha256'].items():
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT):
            raise ValueError('Snapshot path escapes the repository')
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Snapshot fingerprint changed: {relative}')
    def read(relative):
        with (ROOT / relative).open(encoding='utf-8-sig', newline='') as stream:
            return list(csv.DictReader(stream))
    history = read(config['history_csv'])
    catalogue = read(config['players_csv'])
    if not history or list(history[0]) != taxonomy['original_column_order']:
        raise ValueError('Unexpected history schema')
    if not catalogue or len({p['element'] for p in catalogue}) != len(catalogue):
        raise ValueError('Empty or duplicate player catalogue')
    players = [{**p, 'id': p['element'], 'price': float(p['price_millions'])}
               for p in catalogue]
    return {'scenario': config, 'players': players}, history
