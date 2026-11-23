"""V3 retains historical numeric evidence when the same interval is explicit."""
import contextlib
import io
import json
import unittest
from snapshot import ROOT
from search_tools import ResearchTools

class SnapshotRegressionTests(unittest.TestCase):
    def test_full_coverage_and_original_gw1_19_values(self):
        tools=ResearchTools()
        self.assertEqual(tools.describe_snapshot()['last_completed_gameweek'],38)
        self.assertEqual({int(r['GW']) for r in tools.history},set(range(1,39)))
        trace=json.loads((ROOT/'appendix/results/search_agent/v1/traces/20261119-144223-292e1ef6d6c24dd4a5ee038d51eaa29b.json').read_text(encoding='utf-8'))
        expected=next(s['observation'] for s in trace['steps'] if s.get('action',{}).get('tool')=='find_players')
        with contextlib.redirect_stdout(io.StringIO()):
            observed=tools.find_players('MID',6,metric='points',start_gameweek=1,end_gameweek=19)
        self.assertEqual(observed['eligible_count'],expected['eligible_count'])
        for actual,old in zip(observed['players'],expected['players']):
            for field in ('id','name','points','minutes','price_millions','xg','xa','window_start_gw','window_end_gw'):
                self.assertEqual(actual[field],old[field])
        self.assertEqual(tools.resolve_period(window_gameweeks=38),(1,38))

if __name__=='__main__':
    unittest.main()
