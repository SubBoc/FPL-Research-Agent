"""Preserve dictionary 1.0, then document the unchanged V3 research contract."""
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def main():
    source = ROOT / 'fpl_data_taxonomy.json'
    original_bytes = source.read_bytes()
    original = json.loads(original_bytes)
    if original['taxonomy_version'] != '1.0':
        raise ValueError('This one-time update expects dictionary 1.0')
    archive = ROOT / 'appendix/taxonomy/schema-1.0/fpl_data_taxonomy.json'
    if archive.exists():
        raise ValueError('Original dictionary already preserved; refusing to overwrite it')
    archive.parent.mkdir(parents=True, exist_ok=True)
    archive.write_bytes(original_bytes)
    archive_manifest = {
        'producer': 'appendix/maintenance/update_fpl_taxonomy.py',
        'source_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'original_path': 'fpl_data_taxonomy.json',
        'preserved_path': archive.relative_to(ROOT).as_posix(),
        'sha256': hashlib.sha256(original_bytes).hexdigest(),
        'note': 'Dictionary edition 1.0, not agent prototype V1. Exact original working-file bytes retained.',
    }
    (archive.parent / 'manifest.json').write_text(json.dumps(archive_manifest, indent=2) + '\n', encoding='utf-8', newline='\n')
    config = json.loads((ROOT / 'app/config.json').read_text(encoding='utf-8'))
    version = json.loads((ROOT / 'app/version.json').read_text(encoding='utf-8'))['prototype_version']
    sys.path.insert(0, str(ROOT / 'app'))
    from search_tools import ResearchTools, METRICS, POSITIONS

    roles = {
        'identity_and_catalogue': ['element', 'name', 'position', 'team'],
        'fixture_and_period_selection': ['GW', 'fixture', 'kickoff_time'],
        'historical_price': ['value'],
        'aggregated_measurements': ['minutes', 'total_points', 'expected_goals', 'expected_assists'],
        'loader_consistency_only': ['round'],
    }
    used = {field for group in roles.values() for field in group}
    role_for = {field: role for role, names in roles.items() for field in names}
    fields = deepcopy(original['fields'])
    for name, definition in fields.items():
        for key in ('observed_raw_values', 'observed_categories', 'quality_issue'):
            definition.pop(key, None)
        definition['current_use'] = role_for.get(name, 'retained_source_column_not_used_by_current_research')
    fields['position']['note'] = 'Raw FPL categories include all four positions. The research tools support MID/FWD only; do not narrow the raw-file schema to the app subset.'
    fields['value']['derived_conversion']['output'] = 'price_millions'
    fields['value']['note'] = 'Recorded fixture-row price, selected at/before the query end. Not a live price or a verified deadline-time market snapshot.'
    fields['expected_goal_involvements']['note'] = 'Retained source field. Active xgi_per90 is computed from summed expected_goals plus expected_assists, not this independently rounded column.'
    fields['fixture']['note'] = 'Within-season match ID. Different fixture IDs in one gameweek must remain separate.'
    fields['GW']['note'] = 'Gameweek label used for inclusive historical query bounds. The loader checks agreement with round.'

    metrics = [
        {'name': 'price_millions', 'aggregation': 'latest_price', 'source_fields': ['value'], 'scale': 0.1, 'unit': 'GBP million'},
        {'name': 'price_gameweek', 'aggregation': 'latest_price_gameweek', 'source_fields': ['GW'], 'unit': 'gameweek'},
        {'name': 'minutes', 'aggregation': 'sum', 'source_fields': ['minutes'], 'unit': 'minutes'},
        {'name': 'points', 'aggregation': 'sum', 'source_fields': ['total_points'], 'unit': 'FPL points', 'note': 'Already includes awarded scoring components; do not add goals, assists or bonus again.'},
        {'name': 'xg', 'aggregation': 'sum', 'source_fields': ['expected_goals'], 'unit': 'expected goals'},
        {'name': 'xa', 'aggregation': 'sum', 'source_fields': ['expected_assists'], 'unit': 'expected assists'},
        {'name': 'points_per_million', 'aggregation': 'ratio', 'numerator_metrics': ['points'], 'denominator_metric': 'price_millions', 'scale': 1, 'unit': 'FPL points per GBP million'},
        {'name': 'xg_per90', 'aggregation': 'ratio', 'numerator_metrics': ['xg'], 'denominator_metric': 'minutes', 'scale': 90, 'unit': 'expected goals per 90 minutes'},
        {'name': 'xa_per90', 'aggregation': 'ratio', 'numerator_metrics': ['xa'], 'denominator_metric': 'minutes', 'scale': 90, 'unit': 'expected assists per 90 minutes'},
        {'name': 'xgi_per90', 'aggregation': 'ratio', 'numerator_metrics': ['xg', 'xa'], 'denominator_metric': 'minutes', 'scale': 90, 'unit': 'expected goal involvements per 90 minutes'},
    ]
    checks = [
        ('A-001', 'Configured source fingerprint and exact ordered CSV schema', 'app/snapshot.py:load_snapshot', 'verification/shared/audit_submission.py'),
        ('A-002', 'Remove only fully identical copies; reject conflicting player-fixture keys', 'app/snapshot.py:load_snapshot', 'verification/v3/check_bruno_last_ten.py'),
        ('A-003', 'Finite integer GW, IDs, minutes, total_points and value; positive IDs/value; nonnegative minutes', 'app/snapshot.py:load_snapshot', 'app/test_snapshot_regression.py'),
        ('A-004', 'round equals GW and raw positions belong to the source categories', 'app/snapshot.py:load_snapshot', 'verification/v3/check_intervals.py'),
        ('A-005', 'Nonblank xG/xA inputs must be finite and nonnegative; blank values propagate unavailable aggregates', 'app/snapshot.py:load_snapshot; app/search_tools.py:ResearchTools._evidence', 'verification/v3/check_taxonomy_contract.py'),
        ('A-006', 'Available gameweeks match configured inclusive season coverage', 'app/snapshot.py:load_snapshot', 'app/test_snapshot_regression.py'),
        ('A-007', 'Explicit bounds or a trailing window, not both; invalid bounds rejected, not clipped', 'app/search_tools.py:ResearchTools.resolve_period', 'app/test_intervals.py; verification/v3/check_taxonomy_contract.py'),
        ('A-008', 'Recorded price/context selected at or before end GW; no future price substitution', 'app/snapshot.py:catalogue_at; app/search_tools.py:ResearchTools._evidence', 'app/test_intervals.py; verification/v3/check_taxonomy_contract.py'),
        ('A-009', 'Derived metrics obey the documented sums, unit conversion and ratios', 'app/search_tools.py:ResearchTools._evidence', 'verification/v3/check_taxonomy_contract.py; verification/v3/check_intervals.py'),
        ('A-010', 'Zero minutes gives unavailable per-90 rates; no prior player record gives unavailable measurements', 'app/search_tools.py:ResearchTools._evidence', 'verification/v3/check_taxonomy_contract.py'),
        ('A-011', 'Research positions, metric vocabulary and tool parameters agree with the implementation', 'app/search_tools.py:ResearchTools', 'verification/v3/check_taxonomy_contract.py'),
        ('A-012', 'Kickoff timestamps used for ordering parse as explicit UTC datetimes', None, 'verification/v3/check_taxonomy_contract.py'),
    ]
    current = {
        'taxonomy_version': '1.1',
        'title': 'Touchline historical FPL data dictionary and domain rules',
        'created_on': original['created_on'], 'updated_on': '2026-11-23',
        'purpose': 'Codify the data meanings, allowed categories, identities, units, aggregation rules and validation coverage used by the current historical research agent.',
        'artifact_kind': 'data_dictionary_with_controlled_vocabularies_and_domain_rules',
        'important_limit': 'This file documents and classifies the domain. Only explicitly identified portions are read by the runtime; the descriptions do not execute themselves. Results live in dated verification reports, not static PASS labels here.',
        'terminology': {
            'taxonomy': 'Controlled categories such as positions, field categories and ranking metrics.',
            'domain_model': 'Players, fixtures, gameweeks, measurements and their identities, relationships and aggregation rules.',
            'agent_codification': 'This file describes the data contract. Workflow, action validation and model instructions remain in the agent specification and Python POLICY.',
            'versioning': 'taxonomy_version identifies this dictionary edition, independently of the app prototype version.',
        },
        'active_agent': {
            'prototype_version': version, 'version_source': 'app/version.json',
            'scope': 'Historical player research, not a transfer recommender or squad evaluator.',
            'config_source': 'app/config.json', 'season': config['season'],
            'first_gameweek': config['first_gameweek'], 'last_gameweek': config['last_gameweek'],
            'source_csv': config['source_csv'],
            'supported_positions': list(POSITIONS), 'ranking_metrics': list(METRICS),
            'excluded_capabilities': ['live_data', 'current_injuries', 'future_point_forecasts', 'transfer_recommendations', 'squad_evaluation', 'GK_DEF_research'],
            'specification': 'app/agent_spec.md', 'executed_policy': 'app/run_search_agent.py:POLICY',
            'runtime_taxonomy_consumption': ['original_column_order', 'fields.position.allowed_values'],
            'model_context': 'The model receives the runtime POLICY, snapshot metadata, user question and tool observations. This whole JSON and the raw CSV are not automatically inserted into each model request.',
        },
        'evidence_scope': {
            'active_frame': 'Configured fingerprinted 2025/26 CSV, with full-dataset loading and targeted checks documented in current results.',
            'current_evidence': ['results/search_agent/v3/verification/raw_recomputation.json', 'results/search_agent/v3/verification/bruno_last_ten-20261123T135943Z-0da53a39/report.json'],
            'historical_dictionary': archive.relative_to(ROOT).as_posix(),
            'historical_example_scope': 'The previous dictionary used a pasted 2026/27 example. Its raw/parsed sample rows and sample-only pass/fail labels are preserved in the original dictionary, not presented as current CSV findings.',
            'source_provenance': 'The exact external supplier/download URL remains unverified. Retained field references support interpretation, not a claim of supplier identity.',
            'coverage_limit': 'Current checks cover the research contract and relevant input fields. Semantics and cross-field rules for unused columns are not all enforced; confirm them before using those fields for new features.',
        },
        'row_model': {
            'observation_unit': 'One player-fixture record within the configured season, including zero-minute records.',
            'key_within_one_season': ['element', 'fixture'],
            'key_across_seasons': ['season', 'element', 'fixture'],
            'season_column_present': False,
            'season_instruction': 'Season comes from app/config.json; do not join across seasons without a verified identity mapping.',
            'double_gameweek_rule': 'Different fixtures in one gameweek are distinct observations and must be aggregated, not deduplicated.',
            'duplicate_rule': 'Compare full rows. Remove fully identical copies only; reject conflicting player-fixture keys.',
            'blank_gameweek_rule': 'No fixture row is not an observed zero. Under the current reporting convention, a known player with a prior record but no interval rows receives zero interval totals and a warning; a player first recorded after interval end has unavailable totals and prices.',
            'relationships': ['A season contains gameweeks.', 'A fixture is assigned a gameweek.', 'A player can have multiple fixture records in the same gameweek.', 'Recorded price and club context belong to a dated fixture row.'],
        },
        'controlled_vocabularies': {'raw_positions': original['fields']['position']['allowed_values'], 'research_positions': list(POSITIONS), 'ranking_metrics': list(METRICS), 'tools': ['describe_snapshot', 'lookup_players', 'find_players', 'compare_players']},
        'query_contract': {
            'intervals': 'Inclusive start_gameweek and end_gameweek OR trailing window_gameweeks; never both.',
            'default_window_gameweeks': config['default_window_gameweeks'], 'minimum_minutes_default': config['minimum_minutes'],
            'default_ranking_metric': 'points_per_million', 'price_cap_inclusive_default': True,
            'price_ordering': ['GW', 'kickoff_time', 'fixture'],
            'price_rule': 'Latest recorded row at or before interval end; return price_gameweek and warn if stale. Not a live or verified deadline price.',
            'ranking_order': ['metric descending', 'minutes descending', 'name ascending', 'element ID lexicographically ascending'],
            'shortlist_limit_bounds': [1, 10], 'default_shortlist_limit': 5,
            'comparison_id_count_bounds': [1, 3],
            'tool_parameters': {name: [key for key in inspect.signature(getattr(ResearchTools, name)).parameters if key != 'self'] for name in ('describe_snapshot', 'lookup_players', 'find_players', 'compare_players')},
            'clarification_policy': 'The model policy asks for missing shortlist position/budget and ambiguous or unsupported scope; this is an instruction, not a complete deterministic natural-language parser.',
            'controller_contract': 'Only allowlisted JSON actions execute. Comparison IDs must first be observed. See the Python controller for action validation, period protection and loop limits.',
        },
        'field_roles': {**roles, 'retained_but_unused': [name for name in original['original_column_order'] if name not in used]},
        'categories': deepcopy(original['categories']), 'original_column_order': original['original_column_order'],
        'fields': fields,
        'parsing_policy': {
            'preserve_raw': True, 'numbers': 'Strict finite numeric parsing for active measurements; integer fields have no fractional part. Do not convert spreadsheet-looking dates into guessed decimals.',
            'required_loader_values': 'Invalid required GW, IDs, minutes, points, price, round/position consistency or nonblank xG/xA values reject loading; do not repair raw data.',
            'missing_measurements': 'Blank xG/xA may survive loading; the affected tool aggregate and derived rate are unavailable, not zero-imputed.',
            'zero_minutes': 'Per-90 metrics are null when minutes are zero.',
            'empty_interval': 'Use the explicit known-player convention in row_model; do not confuse an absent row with an observed measurement.',
            'timestamps': 'The runtime orders kickoff_time strings. The separate contract verifier checks explicit UTC parsing; this is not an extra loader-enforced datetime parser.',
            'unused_fields': 'Retain original columns and tokens. Full parsing and semantic checks are required before newly using an inactive column; unused numeric/boolean rules are not all enforced by the current loader.',
            'schema_drift': 'Reject a column-order/schema mismatch rather than silently dropping columns.',
        },
        'validation_checks': [{'id': identifier, 'rule': rule, 'runtime_enforcement': runtime, 'verification_sources': verification.split('; '), 'result_location': 'Dated runtime comparison reports under results/; no static pass/fail verdict here.'} for identifier, rule, runtime, verification in checks],
        'derived_fields': metrics,
        'known_limits': ['No live data source or prediction model.', 'Recorded prices have unverified deadline collection timing.', 'Unused source columns retain provisional supplier definitions.', 'Historical pasted-sample display issues are not asserted as current raw-CSV failures.', 'Separate frozen historical-study checks and their unresolved outcomes remain unchanged.'],
        'agent_use_instructions': ['Read the dictionary before loading the CSV.', 'Use source-column definitions and units; distinguish the raw position categories from the narrower research scope.', 'Keep workflow and model instructions authoritative in app/agent_spec.md and the Python POLICY.', 'Do not treat descriptive xG/xA or observed points as future forecasts.', 'Validate executable coverage using verification/v3/check_taxonomy_contract.py and the existing data checks.', 'Keep old outputs and archived dictionary bytes intact.'],
        'reference_sources': original['reference_sources'],
    }
    current['categories']['market']['default_aggregation'] = 'For current historical prices, select the latest recorded fixture row at/before query end; never sum prices. Other market fields are unused and need verified timing before use.'
    current['categories']['fixture_context']['default_timing'] = 'Historical fixture and gameweek context. Final scores are observed post-match; this file does not establish deadline-time availability.'
    if (current['original_column_order'] != original['original_column_order'] or
            current['fields']['position']['allowed_values'] != original['fields']['position']['allowed_values']):
        raise ValueError('Runtime-consumed taxonomy projection changed')
    source.write_text(json.dumps(current, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    map_file = ROOT / 'appendix/relocation_manifest.json'
    manifest = json.loads(map_file.read_text(encoding='utf-8'))
    entry = next(item for item in manifest['files'] if item['original_path'] == 'fpl_data_taxonomy.json')
    if hashlib.sha256(original_bytes).hexdigest() != entry['sha256_before']:
        raise ValueError('Original dictionary does not match the preservation baseline')
    entry['current_path'] = archive.relative_to(ROOT).as_posix()
    manifest.setdefault('subsequent_preservation_moves', []).append({
        'recorded_utc': datetime.now(timezone.utc).isoformat(),
        'producer': 'appendix/maintenance/update_fpl_taxonomy.py',
        'original_path': 'fpl_data_taxonomy.json', 'preserved_path': entry['current_path'],
        'reason': 'Dictionary 1.0 archived intact before the documentation-only 1.1 alignment; V3 runtime projection unchanged.',
    })
    map_file.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    index = ROOT / 'appendix/FILE_INDEX.md'
    lines = index.read_text(encoding='utf-8').splitlines()
    for number, line in enumerate(lines):
        if line.startswith('| fpl_data_taxonomy.json |'):
            relative = os.path.relpath(archive, ROOT / 'appendix').replace('\\', '/')
            lines[number] = '| fpl_data_taxonomy.json | [' + entry['current_path'] + '](<' + relative + '>) |'
    index.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print('Preserved dictionary 1.0 and wrote current-domain edition 1.1; app remains ' + version, flush=True)


if __name__ == '__main__':
    main()
