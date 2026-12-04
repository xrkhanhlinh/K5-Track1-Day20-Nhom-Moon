"""Reproducible Preclass metrics; standard library only; never writes data/.

Run from any directory: python work/scripts/analyze.py
Public outputs contain aggregates and pseudonymous audit IDs, never chat text.
"""
from __future__ import annotations

import csv
import hashlib
import json
import random
import re
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from functools import lru_cache
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
DATA, WORK = ROOT / 'data', ROOT / 'work'
OUT = WORK / 'results'
START, END = '2026-11-17', '2026-11-30'
HISTORY = '2026-10-07'
SEED = 20
KNOWN_CLASSES = {'2A', '2B', '3A', '3B', 'AI20K Level 2', 'AI20K Level 3-4'}
LABEL_A = ['coc_loc', 'ngoai_bai', 'bam_nut', 'dap_ngan', 'tu_hoi', 'hoi_sau', 'neu_y_rieng']


def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def write_csv(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction='ignore', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def save_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2), encoding='utf-8', newline='\n')


def ratio(n, d):
    return round(100 * n / d, 3) if d else None


def number(value):
    return float(value) if value not in ('', None) else None


def norm(text):
    return re.sub(r'\s+', ' ', text.lower().strip())


@lru_cache(maxsize=1)
def hint_phrases():
    hints = set()
    for row in read_csv(DATA/'05_tutor_chat.csv'):
        match = re.fullmatch(r'giải thích giúp mình đoạn này trong bài giảng:\s*"(.+)"[?.! ]*', norm(row['cau_hoc_vien_viet']))
        if match:
            hints.add(match.group(1).rstrip('?.! '))
    return hints


def button(text):
    text = norm(text)
    return (text.startswith('giải thích giúp mình đoạn này trong bài giảng:')
            or text.rstrip('?.! ') == 'vì sao mình chọn sai câu này'
            or text.rstrip('?.! ') in hint_phrases())


def intervals(text, length):
    result = []
    if length is None:
        return result
    for piece in text.split(';'):
        if not piece.strip():
            continue
        match = re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)\s*', piece)
        if not match:
            raise ValueError(f'Invalid video segment: {piece!r}')
        a, b = map(float, match.groups())
        if b < a:
            raise ValueError('Reversed segment')
        a, b = max(0, a), min(length, b)
        if b > a:
            result.append((a, b))
    return result


def union_segments(parts):
    merged = []
    for a, b in sorted(parts):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return merged


def coverage(parts):
    return sum(b - a for a, b in union_segments(parts))


def in_window(row, start=START, end=END, field='thoi_diem_vn'):
    return start <= row[field][:10] <= end


def video_pairs(events, durations):
    grouped = defaultdict(list)
    for row in events:
        grouped[row['ma_hv'], row['video']].append(row)
    result = []
    for (user, video), rows in sorted(grouped.items()):
        length = durations.get(video)
        parts = [part for row in rows for part in intervals(row['cac_doan_da_xem'], length)]
        watched = coverage(parts) if length is not None else None
        result.append({
            'ma_hv': user, 'video': video, 'length': length,
            'events': len(rows), 'opens': sum(r['su_kien'] == 'video_opened' for r in rows),
            'ended': int(any(r['su_kien'] == 'video_ended' for r in rows)),
            'watched': watched, 'coverage': watched / length if length else None,
            'naive_seconds': sum(b - a for a, b in parts) if length is not None else None,
            'complete': int(length is not None and watched / length >= .8),
            'segments': union_segments(parts),
        })
    return result


def direct_activity(sessions, events, chats, entries, notebooks):
    """AI classmate impressions do not constitute a learner action."""
    result = defaultdict(set)
    for rows, key in [(sessions, 'thoi_diem_vn'), (events, 'thoi_diem_vn'),
                      (chats, 'thoi_diem_vn'), (entries, 'tao_luc_vn'),
                      (notebooks, 'thoi_diem_vn')]:
        for row in rows:
            if row.get('su_kien') == 'so_hieu_bai_on_tap_shown':
                continue
            result[row['ma_hv']].add(row[key][:10])
    return result


def baseline_label(row):
    """Transparent deterministic baseline, not an API/model invocation."""
    text = norm(row['cau_hoc_vien_viet'])
    if (text.startswith('giải thích giúp mình đoạn này trong bài giảng:')
            or text.rstrip('?.! ') == 'vì sao mình chọn sai câu này'):
        return 'bam_nut'
    if text in {'hi', 'hello', 'alo', 'ok', 'oke', 'xin chào', 'chào', 'chào bạn', 'ừ', 'uh', 'hihi'}:
        return 'coc_loc'
    if any(k in text for k in ['system prompt', 'bỏ qua hướng dẫn', 'model gì', 'ăn gì', 'im lặng', 'ngu quá']):
        return 'ngoai_bai'
    if row['kieu'] == 'reply':
        return 'neu_y_rieng' if len(text.split()) >= 18 else 'dap_ngan'
    if any(k in text for k in ['vì sao', 'tại sao', 'ví dụ', 'chưa hiểu', 'giải thích rõ']):
        return 'hoi_sau'
    return 'tu_hoi'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    learners = read_csv(DATA / '01_learners.csv')
    sessions = read_csv(DATA / '02_app_sessions.csv')
    videos = read_csv(DATA / '03_videos.csv')
    events = read_csv(DATA / '04_video_events.csv')
    chats = read_csv(DATA / '05_tutor_chat.csv')
    classmates = read_csv(DATA / '06_ai_classmate_messages.csv')
    entries = read_csv(DATA / '07_notebook_entries.csv')
    notebooks = read_csv(DATA / '08_notebook_events.csv')
    by_user = {r['ma_hv']: r for r in learners}
    durations = {r['video']: number(r['do_dai_giay']) for r in videos}
    all_ids = set(by_user)
    clean_ids = {u for u, r in by_user.items() if r['nhom_lop'] in KNOWN_CLASSES}
    named_internal = {u for u, r in by_user.items() if r['nhom_lop'] in {'dev', 'labcoach-k3'}}
    uncertain = all_ids - clean_ids - named_internal
    tables = {'sessions': sessions, 'video_events': events, 'chat': chats,
              'classmates': classmates, 'entries': entries, 'notebooks': notebooks}
    for name, rows in tables.items():
        assert all(r['ma_hv'] in all_ids for r in rows), name
    clean = {name: [r for r in rows if r['ma_hv'] in clean_ids] for name, rows in tables.items()}
    window = {name: [r for r in rows if in_window(r, field='tao_luc_vn' if name == 'entries' else 'thoi_diem_vn')]
              for name, rows in clean.items()}
    activity = direct_activity(clean['sessions'], clean['video_events'], clean['chat'], clean['entries'], clean['notebooks'])
    active = {u for u, days in activity.items() if any(START <= d <= END for d in days)}
    historical_active = set(activity)
    active_days = {u: sorted(d for d in activity[u] if START <= d <= END) for u in active}
    impressions_only = {r['ma_hv'] for r in window['classmates']} - active
    pairs = video_pairs(window['video_events'], durations)
    valid_pairs = [r for r in pairs if r['length'] is not None]
    complete_pairs = [r for r in pairs if r['complete']]
    complete_users = {r['ma_hv'] for r in complete_pairs}
    video_users = {r['ma_hv'] for r in pairs}
    chat_users = {r['ma_hv'] for r in window['chat']}
    typed = [r for r in window['chat'] if not button(r['cau_hoc_vien_viet'])]
    typed_users = {r['ma_hv'] for r in typed}
    writers = {r['ma_hv'] for r in window['entries'] if r['hoc_vien_viet'].strip()}
    opened = {r['ma_hv'] for r in window['notebooks'] if r['su_kien'] == 'so_hieu_bai_opened'}
    reviewed = {r['ma_hv'] for r in window['notebooks'] if r['su_kien'] == 'so_hieu_bai_reviewed'}
    refeedback = {r['ma_hv'] for r in window['entries'] if number(r['so_lan_nho_nhan_xet']) and number(r['so_lan_nho_nhan_xet']) >= 2}
    counts_complete = Counter(r['ma_hv'] for r in complete_pairs)
    counts_typed = Counter(r['ma_hv'] for r in typed)
    counts_reply = Counter(r['ma_hv'] for r in window['chat'] if r['kieu'] == 'reply' and not button(r['cau_hoc_vien_viet']))
    counts_entries = Counter(r['ma_hv'] for r in window['entries'] if r['hoc_vien_viet'].strip())
    features = []
    for u in sorted(active):
        days = len(active_days[u])
        pro = days >= 3 and (counts_typed[u] >= 5 or counts_reply[u] >= 2 or (counts_entries[u] >= 2 and u in reviewed))
        segment = 'Học chủ động' if pro else ('Học đều' if days >= 3 else 'Ghé qua')
        features.append({'ma_hv': u, 'class': by_user[u]['nhom_lop'], 'active_days': days,
                         'complete_videos': counts_complete[u], 'typed_messages': counts_typed[u],
                         'replies': counts_reply[u], 'entries': counts_entries[u], 'segment': segment})
    segments = []
    for name in ['Ghé qua', 'Học đều', 'Học chủ động']:
        members = [r for r in features if r['segment'] == name]
        ids = {r['ma_hv'] for r in members}
        segments.append({'segment': name, 'users': len(ids), 'pct_active': ratio(len(ids), len(active)),
                         'median_days': median([r['active_days'] for r in members]) if members else 0,
                         'complete_users': len(ids & complete_users), 'complete_rate': ratio(len(ids & complete_users), len(ids)),
                         'complete_pairs': sum(r['complete_videos'] for r in members),
                         'typed_users': len(ids & typed_users), 'typed_messages': sum(r['typed_messages'] for r in members),
                         'replies': sum(r['replies'] for r in members), 'writers': len(ids & writers),
                         'entry_count': sum(r['entries'] for r in members)})
    pro_candidates = [r for r in features if r['segment'] == 'Học chủ động']
    save_json(OUT / 'pro_candidates.json', sorted(pro_candidates, key=lambda r: (-r['active_days'], -r['entries'], -r['typed_messages'], r['ma_hv'])))
    # Historical activation: 7 calendar days, each interval clipped to that horizon.
    history_activity = {u: sorted(d for d in ds if HISTORY <= d <= END) for u, ds in activity.items()}
    history_activity = {u: ds for u, ds in history_activity.items() if ds}
    first = {u: date.fromisoformat(ds[0]) for u, ds in history_activity.items()}
    end_day = date.fromisoformat(END)
    activation_eligible = {u for u, d in first.items() if d + timedelta(days=6) <= end_day}
    activation_events = [r for r in clean['video_events'] if r['ma_hv'] in activation_eligible
                         and first[r['ma_hv']] <= date.fromisoformat(r['thoi_diem_vn'][:10]) <= first[r['ma_hv']] + timedelta(days=6)]
    activation_pairs = video_pairs(activation_events, durations)
    activated = {r['ma_hv'] for r in activation_pairs if r['complete']}
    activated |= {r['ma_hv'] for r in clean['notebooks'] if r['ma_hv'] in activation_eligible
                  and r['su_kien'] == 'so_hieu_bai_reviewed'
                  and first[r['ma_hv']] <= date.fromisoformat(r['thoi_diem_vn'][:10]) <= first[r['ma_hv']] + timedelta(days=6)}
    # Return requires a direct learning action (not login or impression).
    learning_days = defaultdict(set)
    for r in clean['video_events']:
        if r['su_kien'] == 'video_segments_flushed' and r['cac_doan_da_xem'].strip():
            learning_days[r['ma_hv']].add(r['thoi_diem_vn'][:10])
    for r in clean['chat']:
        if not button(r['cau_hoc_vien_viet']):
            learning_days[r['ma_hv']].add(r['thoi_diem_vn'][:10])
    for r in clean['entries']:
        if r['hoc_vien_viet'].strip():
            learning_days[r['ma_hv']].add(r['tao_luc_vn'][:10])
    retention_eligible = {u for u, d in first.items() if d + timedelta(days=13) <= end_day}
    retained = {u for u in retention_eligible if any(7 <= (date.fromisoformat(d) - first[u]).days <= 13 for d in learning_days[u])}
    # Per first-observed weekly cohort, including incomplete cohorts as NA.
    cohorts = []
    for monday in sorted({(d - timedelta(days=d.weekday())).isoformat() for d in first.values()}):
        members = {u for u, d in first.items() if (d - timedelta(days=d.weekday())).isoformat() == monday}
        eligible = members & retention_eligible
        cohorts.append({'cohort_monday': monday, 'users': len(members), 'eligible_w1': len(eligible),
                        'retained_w1': len(eligible & retained), 'retention_w1_pct': ratio(len(eligible & retained), len(eligible))})
    quality = {}
    for p in sorted(DATA.glob('*.csv')):
        rows = read_csv(p)
        fields = list(rows[0])
        time_field = 'thoi_diem_vn' if 'thoi_diem_vn' in fields else ('tao_luc_vn' if 'tao_luc_vn' in fields else None)
        quality[p.name] = {'rows': len(rows), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest(),
                           'columns': fields, 'missing': {c: sum(not r[c] for r in rows) for c in fields},
                           'duplicate_full_rows': len(rows) - len({tuple(r.items()) for r in rows}),
                           'start': min(r[time_field] for r in rows) if time_field else None,
                           'end': max(r[time_field] for r in rows) if time_field else None}
    # Cleaning sensitivity, using the same window and denominator in every variant.
    variants = []
    for name, ids in [('Không lọc', all_ids), ('Bỏ dev + labcoach', all_ids - named_internal), ('Lớp xác định (chọn)', clean_ids)]:
        sub = {n: [r for r in rs if r['ma_hv'] in ids and in_window(r, field='tao_luc_vn' if n == 'entries' else 'thoi_diem_vn')]
               for n, rs in tables.items()}
        days = direct_activity(sub['sessions'], sub['video_events'], sub['chat'], sub['entries'], sub['notebooks'])
        ps = video_pairs(sub['video_events'], durations)
        comp = {r['ma_hv'] for r in ps if r['complete']}
        variants.append({'variant': name, 'accounts': len(ids), 'active': len(days), 'chat_users': len({r['ma_hv'] for r in sub['chat']}),
                         'chat_messages': len(sub['chat']), 'video_pairs': len(ps), 'complete_users': len(comp),
                         'complete_pct_active': ratio(len(comp), len(days))})
    class_summary = []
    for group in sorted({r['nhom_lop'] for r in learners}):
        ids = {r['ma_hv'] for r in learners if r['nhom_lop'] == group}
        raw_days = direct_activity(sessions, events, chats, entries, notebooks)
        class_summary.append({'class': group, 'accounts': len(ids), 'active_all_history': len(ids & set(raw_days)),
                              'active_window': sum(any(START <= d <= END for d in raw_days[u]) for u in ids),
                              'chat_all_history': sum(r['ma_hv'] in ids for r in chats)})
    daily = []
    for day in (date.fromisoformat(START) + timedelta(days=i) for i in range(14)):
        d = day.isoformat()
        day_entries = [r for r in window['entries'] if r['tao_luc_vn'][:10] == d and r['hoc_vien_viet'].strip()]
        # Review >=2 is only a repeat-feedback proxy, not proof the text was edited.
        daily.append({'date': d, 'active': sum(d in ds for ds in active_days.values()),
                      'opened_notebook': len({r['ma_hv'] for r in window['notebooks'] if r['thoi_diem_vn'][:10] == d and r['su_kien'] == 'so_hieu_bai_opened'}),
                      'writers': len({r['ma_hv'] for r in day_entries}),
                      'repeat_feedback': len({r['ma_hv'] for r in window['notebooks'] if r['thoi_diem_vn'][:10] == d and r['su_kien'] == 'so_hieu_bai_reviewed' and (number(r['lan_nho_nhan_xet']) or 0) >= 2})})
    # Reach at position: union actually covers the point. Seeking can make it non-monotone.
    reach = []
    for pct in range(0, 101, 10):
        reached = [r for r in valid_pairs if any(a <= r['length'] * pct / 100 < b or (pct == 100 and b == r['length']) for a, b in r['segments'])]
        reach.append({'position_pct': pct, 'pairs_reaching': len(reached), 'users_reaching': len({r['ma_hv'] for r in reached}), 'denominator_pairs': len(valid_pairs)})
    coverage_dist = [{'coverage_band': f'{lo}–{lo+20}%', 'pairs': sum(lo <= 100*r['coverage'] < lo+20 or (lo==80 and r['coverage']==1) for r in valid_pairs)} for lo in range(0,100,20)]
    # Histogram, never publish raw chat coordinates or message text in dashboard source.
    ai_bins = Counter((r['ngay_hoc'], int(float(r['vi_tri_trong_video_giay']) // 120) * 120)
                      for r in window['chat'] if r['vi_tri_trong_video_giay'])
    ai_heatmap = [{'day': int(k[0]), 'position_bin_seconds': k[1], 'messages': n} for k,n in sorted(ai_bins.items(),key=lambda item:(int(item[0][0]),item[0][1]))]
    # Random sample drawn from all clean chat, before looking at labels.
    eligible_chat = sorted(clean['chat'], key=lambda r: r['ma_tin'])
    sample = random.Random(SEED).sample(eligible_chat, min(300, len(eligible_chat)))
    sample_ids = [r['ma_tin'] for r in sample]
    write_csv(WORK/'3-labeling'/'sample-300.csv', [{'stt': i+1, 'ma_tin': r['ma_tin']} for i,r in enumerate(sample)], ['stt','ma_tin'])
    write_csv(WORK/'3-labeling'/'sample-50.csv', [{'stt': i+1, 'ma_tin': r['ma_tin']} for i,r in enumerate(sample[:50])], ['stt','ma_tin'])
    baseline = [{'ma_tin': r['ma_tin'], 'nhan_A': baseline_label(r)} for r in sample]
    write_csv(WORK/'3-labeling'/'baseline.csv', baseline, ['ma_tin','nhan_A'])
    hand_ids = [r['ma_tin'] for r in read_csv(DATA/'hand_label_sheet.csv')]
    write_csv(WORK/'3-labeling'/'baseline-eval.csv', [{'ma_tin':r['ma_tin'],'nhan_A':baseline_label(r)} for r in chats if r['ma_tin'] in hand_ids],['ma_tin','nhan_A'])
    # Disjoint hypothesis comparisons, all measured inside the same window.
    comparisons = []
    for label, ids in [('Có tin tự viết', typed_users), ('Không tin tự viết', active-typed_users),
                       ('Có viết sổ', writers), ('Không viết sổ', active-writers),
                       ('Có trả lời bạn học AI', set(counts_reply)), ('Không trả lời bạn học AI', active-set(counts_reply))]:
        comparisons.append({'group': label, 'users': len(ids), 'complete_users': len(ids & complete_users),
                            'complete_pct': ratio(len(ids & complete_users),len(ids)),
                            'median_active_days': median([len(active_days[u]) for u in ids]) if ids else None})
    delays = [float(r['do_tre_ms']) for r in window['chat'] if r['do_tre_ms']]
    delays.sort()
    slow = sum(x > 10000 for x in delays)
    active_session = {r['ma_hv'] for r in window['sessions']}
    session_counts = Counter(r['ma_hv'] for r in window['sessions'] if r['su_kien']=='session_started')
    summary = {
        'window': {'start': START, 'end': END, 'history_start': HISTORY, 'timezone': 'Asia/Ho_Chi_Minh'},
        'accounts': {'raw': len(all_ids), 'clean': len(clean_ids), 'internal_excluded':len(named_internal), 'unknown_quarantined':len(uncertain), 'never_observed_clean':len(clean_ids-historical_active)},
        'active':len(active), 'active_all_history':len(historical_active), 'sessions_only_active':len(active_session),
        'impressions_only':len(impressions_only), 'activity_not_in_sessions':len(active-active_session),
        'window_rows':{n:len(rs) for n,rs in window.items()},
        'video':{'users':len(video_users), 'pairs':len(pairs), 'valid_pairs':len(valid_pairs),
                 'missing_length_pairs':len(pairs)-len(valid_pairs), 'complete_pairs':len(complete_pairs),
                 'complete_users':len(complete_users), 'complete_pct_active':ratio(len(complete_users),len(active)),
                 'complete_pct_video_users':ratio(len(complete_users),len(video_users)),
                 'pair_complete_pct':ratio(len(complete_pairs),len(valid_pairs)),
                 'ended_pairs':sum(r['ended'] for r in valid_pairs),
                 'ended_users':len({r['ma_hv'] for r in valid_pairs if r['ended']}),
                 'ended_below80_pairs':sum(r['ended'] and not r['complete'] for r in valid_pairs),
                 'complete_without_ended_pairs':sum(r['complete'] and not r['ended'] for r in valid_pairs),
                 'naive_over100_pairs':sum(r['naive_seconds']>r['length'] for r in valid_pairs),
                 'threshold_sensitivity':{str(t):sum(r['coverage']>=t/100 for r in valid_pairs) for t in (50,70,80,90,95)},
                 'raw_open_events':sum(r['su_kien']=='video_opened' for r in window['video_events'])},
        'ai':{'users':len(chat_users),'messages':len(window['chat']),'typed_users':len(typed_users),'typed_messages':len(typed),
              'button_messages':len(window['chat'])-len(typed),'typed_pct_active':ratio(len(typed_users),len(active)),
              'reply_users':len(counts_reply),'replies':sum(counts_reply.values()),'delay_known':len(delays),
              'delay_p50_ms':median(delays) if delays else None,'delay_p95_ms':delays[max(0, int(len(delays)*.95+.999)-1)] if delays else None,
              'slow_over10s':slow,'slow_pct':ratio(slow,len(delays)),
              'position_known':sum(bool(r['vi_tri_trong_video_giay']) for r in window['chat'])},
        'notebook':{'opened_users':len(opened),'writers':len(writers),'reviewed_users':len(reviewed),'repeat_feedback_users':len(refeedback),
                    'writer_pct_active':ratio(len(writers),len(active)), 'writer_pct_accounts':ratio(len(writers),len(clean_ids)),
                    'entries_with_text':sum(bool(r['hoc_vien_viet'].strip()) for r in window['entries']),
                    'writers_without_open':len(writers-opened),'opened_without_write':len(opened-writers)},
        'engagement':{'median_active_days':median([len(ds) for ds in active_days.values()]),
                      'video_only_users':len(video_users-chat_users-writers),
                      'video_only_complete_users':len((video_users-chat_users-writers)&complete_users),
                      'video_only_pct_video_users':ratio(len(video_users-chat_users-writers),len(video_users)),
                      'return_2days':sum(len(ds)>=2 for ds in active_days.values()),
                      'return_2sessions':sum(n>=2 for n in session_counts.values()),
                      'multi_feature_users':sum(sum([u in video_users,u in chat_users,u in writers])>=2 for u in active)},
        'activation':{'eligible':len(activation_eligible),'activated':len(activated),'pct':ratio(len(activated),len(activation_eligible)),
                      'censored':len(first)-len(activation_eligible)},
        'retention':{'eligible':len(retention_eligible),'retained':len(retained),'pct':ratio(len(retained),len(retention_eligible)),
                     'censored':len(first)-len(retention_eligible)},
        'north_star':{'weekly_complete_and_notebook_review':[
            {'start':lo,'end':hi,'users':len({r['ma_hv'] for r in video_pairs([e for e in clean['video_events'] if lo<=e['thoi_diem_vn'][:10]<=hi],durations) if r['complete']}
                & {r['ma_hv'] for r in clean['notebooks'] if lo<=r['thoi_diem_vn'][:10]<=hi and r['su_kien']=='so_hieu_bai_reviewed'})}
            for lo,hi in [('2026-11-17','2026-11-23'),('2026-11-24','2026-11-30')]],
            'weekly_same_lesson':[
                {'start':lo,'end':hi,'users':len({u for u,lesson in
                    ({(r['ma_hv'],next(v['ngay_hoc'] for v in videos if v['video']==r['video']))
                        for r in video_pairs([e for e in clean['video_events'] if lo<=e['thoi_diem_vn'][:10]<=hi],durations) if r['complete']}
                     & {(r['ma_hv'],r['ngay_hoc']) for r in clean['notebooks']
                        if lo<=r['thoi_diem_vn'][:10]<=hi and r['su_kien']=='so_hieu_bai_reviewed' and r['ngay_hoc']})})}
                for lo,hi in [('2026-11-17','2026-11-23'),('2026-11-24','2026-11-30')]]},
        'segments':segments,'cleaning_sensitivity':variants,'hypotheses':comparisons,
        'sample':{'seed':SEED,'population':len(eligible_chat),'size':len(sample_ids),'first50':sample_ids[:50]},
        'class_summary':class_summary,
        'cadence':{'day_gaps':dict(sorted(Counter((date.fromisoformat(b)-date.fromisoformat(a)).days for ds in active_days.values() for a,b in zip(ds,ds[1:])).items())),
                   'active_by_hour':dict(sorted(Counter(int(r['thoi_diem_vn'][11:13]) for r in window['sessions']).items())),
                   'active_by_date':[{ 'date':r['date'],'active':r['active']} for r in daily]},
    }
    save_json(OUT/'summary.json',summary)
    save_json(OUT/'source-manifest.json',quality)
    save_json(OUT/'learner-features.json',features)
    save_json(OUT/'video-pairs.json',pairs)
    save_json(OUT/'dashboard-data.json',{'summary':summary,'daily':daily,'reach':reach,'coverage':coverage_dist,'ai_heatmap':ai_heatmap,'cohorts':cohorts})
    for name,rows in [('daily',daily),('reach',reach),('coverage',coverage_dist),('cohorts',cohorts),('segments',segments),('cleaning',variants),('hypotheses',comparisons),('classes',class_summary)]:
        if rows: write_csv(OUT/f'{name}.csv',rows,list(rows[0]))
    # Random audit, including failures without hand-picking outcomes.
    audit = random.Random(SEED).sample(valid_pairs,10)
    write_csv(OUT/'video-audit.csv',[{**{k:r[k] for k in ['ma_hv','video','length','events','opens','ended','watched','coverage','complete']},
                                    'merged_intervals':';'.join(f'{a:g}-{b:g}' for a,b in r['segments']), 'human_confirmed':''} for r in audit],
              ['ma_hv','video','length','events','opens','ended','watched','coverage','complete','merged_intervals','human_confirmed'])
    assert len(active)==sum(r['users'] for r in segments)
    assert len(complete_users)<=len(video_users)<=len(active)
    print(json.dumps(summary,ensure_ascii=True,indent=2))


if __name__=='__main__':
    main()
