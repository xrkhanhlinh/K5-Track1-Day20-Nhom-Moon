"""Independent interval-sweep reconciliation, horizon and publication checks."""
from collections import defaultdict, Counter
from datetime import date,timedelta
from decimal import Decimal
import hashlib
import json
import re
import struct
import subprocess
from analyze import DATA,WORK,OUT,START,END,KNOWN_CLASSES,read_csv,save_json,coverage,intervals,video_pairs,number


def independent_seconds(rows,length):
    """Endpoint sweep with Decimal; independent of the production sort/merge."""
    delta=defaultdict(int)
    cap=Decimal(str(length))
    for row in rows:
        for token in row['cac_doan_da_xem'].split(';'):
            if not token.strip():continue
            a,b=[Decimal(v.strip()) for v in token.split('-')]
            a=max(Decimal(0),a);b=min(cap,b)
            if b>a:delta[a]+=1;delta[b]-=1
    total=Decimal(0);level=0;previous=None
    for point,change in sorted(delta.items()):
        if previous is not None and level>0:total+=point-previous
        level+=change;previous=point
    assert level==0
    return float(total)


def main():
    checks={}
    # Meaningful edge cases: overlap, adjacency, clipping, empty / unknown duration.
    assert coverage([(0,30),(20,40),(40,50),(10,15)])==50
    assert coverage(intervals('0-30;20-60;70-120',100))==90
    assert coverage(intervals('',100))==0
    assert intervals('0-30',None)==[]
    try:intervals('10-5',100)
    except ValueError:pass
    else:raise AssertionError('Reversed segments must not be silently accepted')
    checks['interval_edge_cases']='passed'
    manifest=json.loads((OUT/'source-manifest.json').read_text(encoding='utf-8'))
    for name,m in manifest.items():
        assert hashlib.sha256((DATA/name).read_bytes()).hexdigest()==m['sha256'],name
    diff=subprocess.run(['git','diff','--quiet','--','data','docs'],cwd=WORK.parent,capture_output=True)
    assert diff.returncode==0,'Original data/docs changed'
    checks['original_data_docs_unchanged']=True
    learners=read_csv(DATA/'01_learners.csv')
    valid={x['ma_hv'] for x in learners if x['nhom_lop'] in KNOWN_CLASSES}
    events=[x for x in read_csv(DATA/'04_video_events.csv') if x['ma_hv'] in valid and START<=x['thoi_diem_vn'][:10]<=END]
    groups=defaultdict(list)
    for row in events:groups[row['ma_hv'],row['video']].append(row)
    pairs=json.loads((OUT/'video-pairs.json').read_text(encoding='utf-8'))
    independent={}
    for row in pairs:
        assert row['ma_hv'] in valid
        if row['length'] is None:continue
        actual=independent_seconds(groups[row['ma_hv'],row['video']],row['length'])
        assert abs(actual-row['watched'])<1e-7,(row['ma_hv'],row['video'])
        assert 0<=actual<=row['length']+1e-7
        assert int(actual/row['length']>=.8)==row['complete']
        independent[row['ma_hv'],row['video']]=actual
    checks['all_video_pairs_independently_reconciled']=len(independent)
    audits=read_csv(OUT/'video-audit.csv')
    audit_results=[{'ma_hv':x['ma_hv'],'video':x['video'],'production_seconds':float(x['watched']),
                   'independent_seconds':independent[x['ma_hv'],x['video']],
                   'matches':abs(float(x['watched'])-independent[x['ma_hv'],x['video']])<1e-7}
                  for x in audits]
    checks['random_video_audit_matches']=sum(x['matches'] for x in audit_results)
    assert checks['random_video_audit_matches']==10
    summary=json.loads((OUT/'summary.json').read_text(encoding='utf-8'))
    assert sum(r['complete'] for r in pairs)==summary['video']['complete_pairs']
    assert len({r['ma_hv'] for r in pairs if r['complete']})==summary['video']['complete_users']
    assert sum(x['users'] for x in summary['segments'])==summary['active']
    assert summary['retention']['eligible']+summary['retention']['censored']==summary['activation']['eligible']+summary['activation']['censored']
    checks['numerators_denominators_and_segment_partition']='passed'
    # Independent review of W1: SQL-style sets, explicit date cutoffs and day offsets.
    direct=defaultdict(set);learning=defaultdict(set)
    for filename,field in [('02_app_sessions.csv','thoi_diem_vn'),('04_video_events.csv','thoi_diem_vn'),
                           ('05_tutor_chat.csv','thoi_diem_vn'),('07_notebook_entries.csv','tao_luc_vn'),('08_notebook_events.csv','thoi_diem_vn')]:
        for x in read_csv(DATA/filename):
            if x['ma_hv'] not in valid or x.get('su_kien')=='so_hieu_bai_on_tap_shown':continue
            day=date.fromisoformat(x[field][:10])
            if day>=date(2026,10,7):direct[x['ma_hv']].add(day)
    eligible={u:min(ds) for u,ds in direct.items() if min(ds)<=date(2026,11,17)}
    assert len(eligible)==summary['retention']['eligible']
    assert all(first+timedelta(days=13)<=date(2026,11,30) for first in eligible.values())
    checks['retention_followup_horizon']='passed'
    labels=read_csv(WORK/'3-labeling'/'labels.csv')
    sample=read_csv(WORK/'3-labeling'/'sample-300.csv')
    assert len(labels)==len({x['ma_tin'] for x in labels})==300
    assert [x['ma_tin'] for x in labels]==[x['ma_tin'] for x in sample]
    raw_chat={x['ma_tin']:x for x in read_csv(DATA/'05_tutor_chat.csv')}
    assert all(raw_chat[x['ma_tin']]['ma_hv'] in valid for x in labels)
    human=read_csv(WORK/'3-labeling'/'hand-labels.csv')
    label_summary=json.loads((OUT/'label-summary.json').read_text(encoding='utf-8'))
    confirmation=json.loads((WORK/'review-confirmations.json').read_text(encoding='utf-8'))
    checks['human_consensus_labels_available']=sum(bool(x['nhan_chot']) for x in human)
    checks['independent_human_gold_available']=label_summary['evaluation']['human_gold_n']
    manual=confirmation['video_review']
    assert manual['matches']+manual['mismatches']==manual['sample_size']
    checks['manual_video_review_reported']={k:manual[k] for k in ['sample_size','matches','mismatches','mismatch_alias','ma_hv','video']}
    assert label_summary['evaluation']['consensus_n']==confirmation['label_review']['eval_count']==30
    assert confirmation['label_review']['sample_count']==len(labels)==300
    # Check that the 20 reviewed replies are the declared systematic sample.
    reviewed=read_csv(WORK/'3-labeling'/'ai-answer-review.csv')
    pro_users={x['ma_hv'] for x in reviewed}
    for user in pro_users:
        user_rows=sorted([x for x in raw_chat.values() if x['ma_hv']==user],key=lambda x:(x['thoi_diem_vn'],x['ma_tin']))
        expected={user_rows[i*(len(user_rows)-1)//4]['ma_tin'] for i in range(5)}
        actual={x['ma_tin'] for x in reviewed if x['ma_hv']==user}
        assert expected==actual,(user,expected,actual)
    checks['systematic_ai_answer_reviews']=len(reviewed)
    page=(WORK/'dashboard'/'dashboard.html').read_text(encoding='utf-8')
    assert page.count('class="kpi"')==6
    assert not re.search(r'\bHV[0-9A-F]{6}\b|\bT\d{5}\b',page)
    assert '<html lang="vi">' in page
    png=(WORK/'dashboard'/'dashboard.png').read_bytes()
    assert png[:8]==b'\x89PNG\r\n\x1a\n'
    checks['dashboard_png_dimensions']=list(struct.unpack('>II',png[16:24]))
    checks['dashboard_aggregate_only_and_six_kpis']='passed'
    public_files=[p for p in WORK.rglob('*') if p.is_file() and '.private' not in p.parts
                  and '__pycache__' not in p.parts and p.suffix in {'.md','.html','.csv','.json','.py'}]
    long_texts={x[k] for filename,k in [('05_tutor_chat.csv','cau_hoc_vien_viet'),('07_notebook_entries.csv','hoc_vien_viet')]
                for x in read_csv(DATA/filename) if len(x[k].split())>=20}
    for path in public_files:
        text=path.read_text(encoding='utf-8-sig')
        assert not any(t in text for t in long_texts),f'Long learner text in {path}'
    checks['no_full_long_learner_text_in_public_work_files']=True
    result={'status':'passed','checks':checks,'video_audit':audit_results,
            'limits':['Manual video review is user-reported 9/10; alias mapping is needed to trace the discrepancy.',
                      'Joint review of AI labels is recorded separately from independent blind annotations.',
                      'No live app screenshot has been supplied.','AI labels are not validated learning outcomes.']}
    save_json(OUT/'verification.json',result)
    print(json.dumps(result,ensure_ascii=True,indent=2))


if __name__=='__main__':main()
