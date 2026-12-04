"""Read private source context on demand; stdout only, never exports learner text.

python work/scripts/inspect_chat.py sample 0 50
python work/scripts/inspect_chat.py user HV365409
python work/scripts/inspect_chat.py answers HV365409
python work/scripts/inspect_chat.py eval
"""
import json
import sys
from datetime import datetime
from collections import defaultdict
from analyze import DATA, WORK, read_csv, in_window, video_pairs, number, button

sys.stdout.reconfigure(encoding='utf-8')
rows = read_csv(DATA/'05_tutor_chat.csv')
by_id = {r['ma_tin']:r for r in rows}
contexts = {}
previous = {}
for r in sorted(rows, key=lambda r:(r['thoi_diem_vn'],r['ma_tin'])):
    key = r['ma_hv'],r['video']
    p = previous.get(key)
    if p and (datetime.fromisoformat(r['thoi_diem_vn'])-datetime.fromisoformat(p['thoi_diem_vn'])).total_seconds()<=2700:
        contexts[r['ma_tin']] = p
    previous[key] = r

mode = sys.argv[1]
if mode=='sample':
    ids=[r['ma_tin'] for r in read_csv(WORK/'3-labeling'/'sample-300.csv')][int(sys.argv[2]):int(sys.argv[3])]
elif mode=='eval':
    ids=[r['ma_tin'] for r in read_csv(DATA/'hand_label_sheet.csv')]
elif mode in ('user','answers'):
    rs=[r for r in rows if r['ma_hv']==sys.argv[2]]
    ids=[r['ma_tin'] for r in rs]
else:
    ids=sys.argv[1:]

for id_ in ids:
    r=by_id[id_]
    p=contexts.get(id_)
    result={'id':id_,'user':r['ma_hv'],'day':r['ngay_hoc'],'date':r['thoi_diem_vn'],
            'type':r['kieu'],'text':r['cau_hoc_vien_viet'],'responding_to':r['loi_ai_dang_duoc_tra_loi'],
            'previous':p['cau_hoc_vien_viet'] if p else '',
            'previous_ai':''}
    if mode in ('user','answers'):
        result['ai']=r['cau_ai_tra_loi']
    print(json.dumps(result,ensure_ascii=False))
