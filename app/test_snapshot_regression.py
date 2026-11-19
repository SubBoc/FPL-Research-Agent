"""Check that cleanup preserves earlier tool observations, including known limits."""
import contextlib
import io
import json
import unittest
from snapshot import ROOT
from search_tools import ResearchTools


class SnapshotRegressionTests(unittest.TestCase):
    def test_saved_observations_and_cutoff_are_preserved(self):
        tools = ResearchTools()
        self.assertEqual(tools.describe_snapshot()['last_completed_gameweek'],19)
        names = ('20261119-144223-292e1ef6d6c24dd4a5ee038d51eaa29b.json',
                 '20261119-153104-7ccdb64d77f748f0abc1333ad6694209.json',
                 '20261119-153318-e16982b65bb14d6497bdd22823a26ca3.json',
                 '20261119-160325-e24ccc50601b4f8cbbf63e01e54459be.json')
        for name in names:
            trace = json.loads((ROOT/'results/search_agent/v1/traces'/name).read_text(encoding='utf-8'))
            for step in trace['steps']:
                if not step.get('action'):
                    continue
                with self.subTest(trace=name,tool=step['action']['tool']):
                    with contextlib.redirect_stdout(io.StringIO()):
                        observed = getattr(tools,step['action']['tool'])(**step['action']['arguments'])
                    self.assertEqual(observed,step['observation'])
        # The owner explicitly deferred changing the period contract in this cleanup.
        with self.assertRaises(ValueError):
            tools.find_players('MID',6,window_gameweeks=38)


if __name__ == '__main__':
    unittest.main()
