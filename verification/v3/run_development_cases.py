"""Replay exposed development prompts against a running V3 app.

Uses the signed-in Copilot allowance through the local server. This is not a
held-out evaluation; original failure records remain untouched.
"""
import argparse
import json
from pathlib import Path
import time
import urllib.request
import uuid

ROOT=Path(__file__).resolve().parents[2]
CASES=[
    ('Compare Granit Xhaka and Harry Wilson over the first five completed gameweeks on points, minutes and price.',(1,5)),
    ("Give an overview of Granit Xhaka's performance over the first 10 GWs",(1,10)),
    ('Find me the top 5 midfielders in terms of total points over the entire 2025/26 season, GW1–38. Budget: £6 million.',(1,38)),
]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',type=int,default=8766)
    args=parser.parse_args()
    origin=f'http://127.0.0.1:{args.port}'
    with urllib.request.urlopen(origin+'/api/snapshot',timeout=10) as response:
        snapshot=json.load(response)
    if snapshot.get('prototype_version')!='v3' or snapshot.get('last_completed_gameweek')!=38:
        raise ValueError('Start the V3 full-season app before running these cases')
    report={'producer':'verification/v3/run_development_cases.py','prototype_version':'v3',
            'scope':'Exposed development replays; tool interval assertions, not independent verification of final prose.','cases':[]}
    directory=ROOT/'results/search_agent/v3/verification'
    directory.mkdir(parents=True,exist_ok=True)
    target=directory/(time.strftime('development_cases-%Y%m%d-%H%M%S-')+uuid.uuid4().hex[:8]+'.json')
    try:
        for prompt,period in CASES:
            case={'prompt':prompt,'expected_period':list(period)}
            report['cases'].append(case)
            request=urllib.request.Request(origin+'/api/search',data=json.dumps({'question':prompt}).encode('utf-8'),
                headers={'Content-Type':'application/json','Origin':origin})
            with urllib.request.urlopen(request,timeout=240) as response:
                result=json.load(response)
            case.update(result=result)
            assert result['snapshot']['prototype_version']=='v3'
            assert result['periods']==[list(period)], result
            records=[p for step in result['evidence']['steps']
                     for p in step.get('observation',{}).get('players',[])]
            assert records and all((p['window_start_gw'],p['window_end_gw'])==period for p in records)
            case['interval_execution']='PASS'
            print(json.dumps({'period':period,'trace':result['trace'],'answer':result['answer']},ensure_ascii=False),flush=True)
        report['interval_execution']='PASS'
    except Exception as exc:
        report['error']=str(exc)
        raise
    finally:
        target.write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        print('Development report: '+str(target.relative_to(ROOT)),flush=True)


if __name__=='__main__':
    main()
