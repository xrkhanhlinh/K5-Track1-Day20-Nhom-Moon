"""Validate and summarize frozen AI annotations. Does not manufacture human gold."""
from collections import Counter
import hashlib
import json
from analyze import WORK, DATA, OUT, LABEL_A, read_csv, write_csv, save_json, button, ratio

B = ['khai_niem','vi_du_ung_dung','thuc_hanh_ky_thuat','bai_tap','tom_tat','dieu_huong_hoc','van_hanh_san_pham','khac']


def artifact_digest(path):
    """Hash label content independently of Git's LF/CRLF and Excel's UTF-8 BOM."""
    return hashlib.sha256(path.read_text(encoding='utf-8-sig').encode('utf-8')).hexdigest()


def confusion(reference, prediction, ids):
    matrix = {label: {other:0 for other in LABEL_A} for label in LABEL_A}
    for id_ in ids:
        matrix[reference[id_]][prediction[id_]] += 1
    return matrix


def main():
    folder = WORK/'3-labeling'
    annotations = read_csv(folder/'model-annotations.csv')
    expected = [r['ma_tin'] for r in read_csv(folder/'sample-300.csv')]
    assert len(annotations)==300 and len({r['ma_tin'] for r in annotations})==300
    assert set(expected)=={r['ma_tin'] for r in annotations}
    by_id={r['ma_tin']:r for r in annotations}
    source={r['ma_tin']:r for r in read_csv(DATA/'05_tutor_chat.csv')}
    overrides=[]
    for row in annotations:
        assert row['nhan_A'] in LABEL_A and row['nhan_B'] in B
        if button(source[row['ma_tin']]['cau_hoc_vien_viet']) and row['nhan_A']!='bam_nut':
            overrides.append(row['ma_tin'])
            row['nhan_A']='bam_nut'
            row['ly_do_ngan']='Nghi chép câu gợi ý trùng nguyên văn mẫu'
    annotations=[by_id[id_] for id_ in expected]
    write_csv(folder/'labels.csv',annotations,['ma_tin','nhan_A','nhan_B','ly_do_ngan'])
    pro=read_csv(folder/'pro-labels.csv')
    pro_ids={'HV365409','HV8B9262','HV66CBDC','HVC3A4A2'}
    assert {r['ma_tin'] for r in pro}=={id_ for id_,r in source.items() if r['ma_hv'] in pro_ids}
    for row in pro:
        assert row['nhan_A'] in LABEL_A and row['nhan_B'] in B
        assert not button(source[row['ma_tin']]['cau_hoc_vien_viet']) or row['nhan_A']=='bam_nut'
        assert row['ma_tin'] not in by_id or row['nhan_A']==by_id[row['ma_tin']]['nhan_A']
    eval_rows=read_csv(folder/'eval-model.csv')
    assert all(not button(source[row['ma_tin']]['cau_hoc_vien_viet']) or row['nhan_A']=='bam_nut' for row in eval_rows)
    human=read_csv(folder/'hand-labels.csv')
    assert {r['ma_tin'] for r in eval_rows}=={r['ma_tin'] for r in human}
    pred={r['ma_tin']:r['nhan_A'] for r in eval_rows}
    baseline={r['ma_tin']:r['nhan_A'] for r in read_csv(folder/'baseline-eval.csv')}
    ids=[r['ma_tin'] for r in human]
    consensus={r['ma_tin']:r['nhan_chot'] for r in human if r['nhan_chot'] in LABEL_A}
    confirmation=json.loads((WORK/'review-confirmations.json').read_text(encoding='utf-8'))
    review=confirmation['label_review']
    for name,digest in review.get('artifact_sha256',{}).items():
        assert artifact_digest(WORK/name)==digest, f'Reviewed artifact changed: {name}'
    # A jointly accepted AI label is a consensus, not a blind independent target.
    gold=consensus if review['method']=='independent_annotation' else {}
    two_humans=[r for r in human if r['nhan_nguoi_1'] in LABEL_A and r['nhan_nguoi_2'] in LABEL_A]
    pair_match=sum(r['nhan_nguoi_1']==r['nhan_nguoi_2'] for r in two_humans)
    # Sample-vs-eval overlap is reported, never described as an untouched holdout.
    summary={'method':'Codex: direct contextual AI annotation; frozen predictions; no external model API',
             'population':2049,'seed':20,'size':len(annotations),'labels_A':dict(Counter(r['nhan_A'] for r in annotations)),
             'labels_B':dict(Counter(r['nhan_B'] for r in annotations)),
             'sample50_B':dict(Counter(r['nhan_B'] for r in annotations[:50])),
             'sample50_other_pct':ratio(sum(r['nhan_B']=='khac' for r in annotations[:50]),50),
             'button_rule_overrides':overrides,
             'sample_eval_overlap':sorted(set(expected)&set(ids)),
             'review':review,
             'evaluation':{'human_gold_n':len(gold),'two_human_n':len(two_humans),
                           'consensus_n':len(consensus),
                           'consensus_method':review['method'],
                           'model_consensus_match':sum(pred[id_]==g for id_,g in consensus.items()),
                           'model_consensus_pct':ratio(sum(pred[id_]==g for id_,g in consensus.items()),len(consensus)),
                           'baseline_consensus_match':sum(baseline[id_]==g for id_,g in consensus.items()),
                           'baseline_consensus_pct':ratio(sum(baseline[id_]==g for id_,g in consensus.items()),len(consensus)),
                           'consensus_model_confusion':confusion(consensus,pred,consensus) if consensus else None,
                           'human_agreement_pct':ratio(pair_match,len(two_humans)),
                           'model_gold_match':sum(pred[id_]==g for id_,g in gold.items()) if gold else None,
                           'model_gold_pct':ratio(sum(pred[id_]==g for id_,g in gold.items()),len(gold)),
                           'baseline_model_agree':sum(pred[id_]==baseline[id_] for id_ in ids),
                           'baseline_model_pct':ratio(sum(pred[id_]==baseline[id_] for id_ in ids),len(ids)),
                           'baseline_model_confusion':confusion(pred,baseline,ids),
                           'human_model_confusion':confusion(gold,pred,gold) if gold else None},
             'pro_profiles':[{'ma_hv':u,'all_messages':sum(source[r['ma_tin']]['ma_hv']==u for r in pro),
                              'labels_A':dict(Counter(r['nhan_A'] for r in pro if source[r['ma_tin']]['ma_hv']==u))}
                             for u in sorted(pro_ids)]}
    save_json(OUT/'label-summary.json',summary)
    print(json.dumps(summary,ensure_ascii=True,indent=2))


if __name__=='__main__':main()
