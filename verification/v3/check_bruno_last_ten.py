"""Recompute the located Bruno test from raw CSV without importing app tools.

Uses fixed criteria saved beside the evidence. This is a retrospective,
same-author pandas verification of an existing trace, not a new model run,
independent human authorship, or an untouched final evaluation.
"""
from datetime import datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import re
import sys
import uuid

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
PROTOCOL = ROOT / 'results/search_agent/v3/verification/bruno_last_ten_protocol_2026-11-23.json'


def main():
    # Read the data definitions before loading any FPL rows.
    taxonomy = json.loads((ROOT / 'fpl_data_taxonomy.json').read_text(encoding='utf-8'))
    config = json.loads((ROOT / 'app/config.json').read_text(encoding='utf-8'))
    protocol = json.loads(PROTOCOL.read_text(encoding='utf-8'))
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ-') + uuid.uuid4().hex[:8]
    destination = ROOT / 'results/search_agent/v3/verification' / ('bruno_last_ten-' + stamp)
    destination.mkdir(parents=True, exist_ok=False)
    source = (ROOT / config['source_csv']).resolve()
    if not source.is_relative_to(ROOT / 'data/raw'):
        raise ValueError('Input escapes data/raw')
    before = hashlib.sha256(source.read_bytes()).hexdigest()
    report = {
        'producer': 'verification/v3/check_bruno_last_ten.py',
        'verifier_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'created_utc': datetime.now(timezone.utc).isoformat(),
        'protocol': str(PROTOCOL.relative_to(ROOT)),
        'protocol_sha256': hashlib.sha256(PROTOCOL.read_bytes()).hexdigest(),
        'prototype_version': 'v3', 'python': sys.version, 'pandas': pd.__version__,
        'source_csv': config['source_csv'], 'source_sha256': before,
        'reference_frame': protocol['reference_frame'],
        'evaluation_type': protocol['evaluation_type'],
        'human_evidence': protocol['human_evidence'], 'checks': [],
        'scope_assessment': 'PARTIAL_SCOPE: saved prompt asked for all positions; tool searches cover MID/FWD only.',
    }
    counts = []

    def count(reason, previous, current):
        line = f'[{reason}] {previous} -> {current} rows'
        counts.append(line)
        print(line, flush=True)

    def check(name, passed, **evidence):
        report['checks'].append({'name': name, 'status': 'PASS' if passed else 'FAIL', **evidence})
        if not passed:
            raise ValueError(name + ': ' + str(evidence))

    try:
        check('source_fingerprint', before == config['source_sha256'])
        raw = pd.read_csv(source, encoding='utf-8-sig', dtype=str, keep_default_na=False)
        print(f'[load] {len(raw)} raw fixture rows', flush=True)
        check('schema', list(raw.columns) == taxonomy['original_column_order'])
        repeated = raw.loc[raw.duplicated(['element', 'fixture'], keep=False)]
        count('inspect repeated player-fixture keys before dropping anything', len(raw), len(repeated))
        differences = repeated.groupby(['element', 'fixture'], dropna=False).nunique(dropna=False)
        check('no_conflicting_key_rows_before_dedup', not differences.gt(1).any(axis=None))
        clean = raw.drop_duplicates().copy()
        count('remove fully identical copies only; preserve distinct double-gameweek fixtures', len(raw), len(clean))
        check('player_fixture_keys_unique_after_exact_copy_removal', not clean.duplicated(['element', 'fixture']).any())
        for field in ('GW', 'round', 'fixture', 'minutes', 'total_points', 'value'):
            clean[field] = pd.to_numeric(clean[field], errors='raise')
            check('valid_integer_' + field, bool(clean[field].map(lambda x: math.isfinite(x) and float(x).is_integer()).all()))
        for field in ('expected_goals', 'expected_assists'):
            clean[field] = pd.to_numeric(clean[field].replace('', float('nan')), errors='raise')
            check('valid_nonnegative_' + field, bool(clean[field].map(
                lambda x: pd.isna(x) or (math.isfinite(x) and x >= 0)).all()))
        check('required_bounds_and_units', bool(clean['GW'].between(config['first_gameweek'], config['last_gameweek']).all()
              and clean['minutes'].ge(0).all() and clean['value'].gt(0).all()
              and clean['round'].eq(clean['GW']).all()
              and clean['position'].isin(taxonomy['fields']['position']['allowed_values']).all()))
        start, end = protocol['start_gameweek'], protocol['end_gameweek']
        check('last_ten_of_configured_season', (start, end) == (config['last_gameweek'] - 9, config['last_gameweek']))
        prior = clean.loc[clean['GW'].le(end)].copy()
        count('price/context rows at or before interval end', len(clean), len(prior))
        latest = prior.sort_values(['GW', 'kickoff_time', 'fixture']).groupby('element', sort=False).tail(1).set_index('element')
        count('select latest context row per player; not deduplication of measurements', len(prior), len(latest))
        window = clean.loc[clean['GW'].between(start, end)].copy()
        count('inclusive requested interval', len(clean), len(window))
        totals = window.groupby('element').agg(
            points=('total_points', lambda s: s.sum(min_count=len(s))),
            minutes=('minutes', lambda s: s.sum(min_count=len(s))),
            xg=('expected_goals', lambda s: s.sum(min_count=len(s))),
            xa=('expected_assists', lambda s: s.sum(min_count=len(s))),
            fixture_count=('fixture', 'size'))
        count('aggregate distinct fixture records to player totals', len(window), len(totals))
        reference = latest[['name', 'position', 'team', 'value', 'GW']].join(totals, validate='one_to_one')
        count('join interval totals to end-period player context', len(latest), len(reference))
        absent = reference['fixture_count'].isna()
        reference.loc[absent, ['points', 'minutes', 'xg', 'xa']] = 0
        reference['price_millions'] = reference['value'] / 10
        reference['price_gameweek'] = reference['GW']
        reference['points_per_million'] = reference['points'] / reference['price_millions']
        denominator = reference['minutes'].where(reference['minutes'].gt(0))
        reference['xg_per90'] = 90 * reference['xg'] / denominator
        reference['xa_per90'] = 90 * reference['xa'] / denominator
        reference['xgi_per90'] = 90 * (reference['xg'] + reference['xa']) / denominator
        trace_path = ROOT / protocol['trace']
        trace = json.loads(trace_path.read_text(encoding='utf-8'))
        report.update(trace=protocol['trace'], trace_sha256=hashlib.sha256(trace_path.read_bytes()).hexdigest(),
                      original_prompt=trace['prompt'], saved_answer=trace['answer'])
        check('original_prompt_identified', trace['prompt'] == protocol['original_prompt'])
        check('trace_periods', trace['requested_interval'] == [start, end] and trace['periods_used'] == [[start, end]])
        actions = [step for step in trace['steps'] if step.get('action', {}).get('tool') == 'find_players']
        check('recorded_searches_cover_supported_positions',
              [step['action']['arguments']['position'] for step in actions] == protocol['tool_positions_to_check'])
        models = []
        for step in trace['steps']:
            step_models = []
            for line in step.get('stdout', '').splitlines():
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                data = event.get('data', {})
                model = data.get('chosenModel') if event.get('type') == 'session.auto_mode_resolved' else None
                if model and model not in step_models:
                    step_models.append(model)
            models.append({'step': step.get('index'), 'models': step_models})
        report['original_model_routes'] = models
        report['sampling_and_seed'] = trace.get('sampling_settings', 'not exposed')
        ranked = {}
        for step in actions:
            arguments = step['action']['arguments']
            position = arguments['position']
            check('arguments_' + position, all(arguments.get(key) == value for key, value in {
                'metric': protocol['ranking_metric'], 'minimum_minutes': protocol['minimum_minutes'],
                'limit': protocol['shortlist_limit'], 'max_price_millions': protocol['recorded_budget_millions'],
                'price_inclusive': True, 'start_gameweek': start, 'end_gameweek': end}.items()))
            pool = reference.loc[reference['position'].eq(position) & reference['minutes'].ge(protocol['minimum_minutes'])
                                 & reference['price_millions'].le(protocol['recorded_budget_millions'])].reset_index()
            count('position, minutes and recorded price eligibility for ' + position, len(reference), len(pool))
            ordered = pool.sort_values(['points', 'minutes', 'name', 'element'], ascending=[False, False, True, True]).head(protocol['shortlist_limit'])
            count('rank full eligible pool then retain shortlist for ' + position, len(pool), len(ordered))
            observed = step['observation']
            check('eligible_count_' + position, observed['eligible_count'] == len(pool), expected=len(pool), observed=observed['eligible_count'])
            check('ordered_ids_' + position, [p['id'] for p in observed['players']] == ordered['element'].tolist())
            for player in observed['players']:
                expected = reference.loc[player['id']]
                for field in ('name', 'position', 'team'):
                    check(f'{position}_{player["id"]}_{field}', player[field] == expected[field])
                check(f'{position}_{player["id"]}_interval', (player['window_start_gw'], player['window_end_gw']) == (start, end))
                for field in ('points', 'minutes', 'xg', 'xa', 'price_millions', 'price_gameweek',
                              'points_per_million', 'xg_per90', 'xa_per90', 'xgi_per90'):
                    value = expected[field]
                    equal = player[field] is None if pd.isna(value) else player[field] is not None and math.isclose(
                        player[field], float(value), rel_tol=protocol['numerical_tolerance']['relative'],
                        abs_tol=protocol['numerical_tolerance']['absolute'])
                    check(f'{position}_{player["id"]}_{field}', equal, expected=None if pd.isna(value) else float(value), observed=player[field])
            ranked[position] = json.loads(ordered.to_json(orient='records'))
        report['reference_shortlists'] = ranked
        candidates = pd.concat([pd.DataFrame(rows) for rows in ranked.values()], ignore_index=True)
        winner = candidates.sort_values(['points', 'minutes', 'name', 'element'], ascending=[False, False, True, True]).iloc[0]
        report['supported_scope_winner'] = json.loads(winner.to_json())
        answer = trace['answer']
        check('saved_prose_winner', bool(re.search(r'Bruno\s+Fernandes', answer)) and 'Bruno' in winner['name'] and 'Fernandes' in winner['name'])
        check('saved_prose_numbers', all(re.search(pattern, answer) for pattern in (
            rf'\b{winner["points"]:g}\s+points', rf'\b{winner["minutes"]:g}\s+minutes',
            rf'£{winner["price_millions"]:.1f}m', rf'GW{int(winner["price_gameweek"])}', rf'GW{start}[–-]{end}')))
        check('scope_restriction_disclosed', 'MID and FWD' in answer)
        fixture_rows = window.loc[window['element'].eq(winner['element']),
                                  ['element', 'name', 'position', 'fixture', 'GW', 'minutes', 'total_points', 'value', 'kickoff_time']]
        count('export winner fixture rows for owner inspection', len(window), len(fixture_rows))
        fixture_rows.to_csv(destination / 'winner_fixture_rows.csv', index=False)
        report['winner_fixture_rows'] = 'winner_fixture_rows.csv'
        report['raw_rows'] = len(raw)
        report['deduplicated_rows'] = len(clean)
        report['numerical_status'] = 'PASS'
    except Exception as exc:
        report['numerical_status'] = 'FAIL'
        report['error'] = f'{type(exc).__name__}: {exc}'
    finally:
        after = hashlib.sha256(source.read_bytes()).hexdigest()
        report['source_sha256_after'] = after
        report['raw_unchanged'] = before == after
        if before != after:
            report['numerical_status'] = 'FAIL'
        (destination / 'row_counts.txt').write_text('\n'.join(counts) + '\n', encoding='utf-8')
        (destination / 'report.json').write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + '\n', encoding='utf-8')
        print('Report: ' + str((destination / 'report.json').relative_to(ROOT)), flush=True)
        print('Numerical verification: ' + report['numerical_status'], flush=True)
        print(report['scope_assessment'], flush=True)
    return 0 if report['numerical_status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
