"""Self-contained HTML dashboard from aggregate JSON only. No dependencies."""
import html
import json
from pathlib import Path
from analyze import OUT, WORK, LABEL_A


def pct(n,d):
    return f'{100*n/d:.1f}%'.replace('.',',') if d else 'N/A'


def svg_chart(series, colors, labels, xlabels, ylabel='', width=600, height=240):
    left,right,top,bottom=45,18,15,40
    w,h=width-left-right,height-top-bottom
    maximum=max([v for line in series for v in line]+[1])*1.12
    parts=[f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{html.escape(ylabel)}">']
    for j in range(5):
        y=top+h-j*h/4
        parts.append(f'<path d="M{left} {y}H{width-right}" stroke="#e4eaf0"/><text x="{left-8}" y="{y+4}" text-anchor="end">{maximum*j/4:.0f}</text>')
    for i,label in enumerate(xlabels):
        x=left+i*w/max(1,len(xlabels)-1)
        if len(xlabels)<=11 or i%2==0 or i==len(xlabels)-1:
            parts.append(f'<text x="{x}" y="{height-15}" text-anchor="middle">{html.escape(str(label))}</text>')
    for values,color,label in zip(series,colors,labels):
        points=' '.join(f'{left+i*w/max(1,len(values)-1):.1f},{top+h-v/maximum*h:.1f}' for i,v in enumerate(values))
        parts.append(f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"/>')
        for i,v in enumerate(values):
            parts.append(f'<circle cx="{left+i*w/max(1,len(values)-1):.1f}" cy="{top+h-v/maximum*h:.1f}" r="3.5" fill="{color}"><title>{html.escape(label)} · {xlabels[i]}: {v}</title></circle>')
    parts.append('</svg><div class="legend">')
    parts.extend(f'<span><i style="background:{c}"></i>{html.escape(l)}</span>' for c,l in zip(colors,labels))
    parts.append('</div>')
    return ''.join(parts)


def bars(values, labels, colors=None):
    maximum=max(values+[1])
    return ''.join(f'<div class="barrow"><span>{html.escape(label)}</span><div class="track"><div style="width:{100*v/maximum:.2f}%;background:{(colors or ["#0f766e"]*len(values))[i]}"></div></div><b>{v}</b></div>' for i,(label,v) in enumerate(zip(labels,values)))


def heatmap(rows):
    w,h=600,265
    maxx=max((r['position_bin_seconds'] for r in rows),default=120)+120
    maxy=max((r['day'] for r in rows),default=1)
    parts=[f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="Số tin theo ngày học và vị trí video">']
    for j in range(5):
        x=46+j*526/4
        parts.append(f'<path d="M{x} 12V225" stroke="#e4eaf0"/><text x="{x}" y="246" text-anchor="middle">{j*maxx/240:.0f}′</text>')
    for day in range(1,maxy+1):
        if day%2==1:
            y=20+(day-1)*195/max(1,maxy-1)
            parts.append(f'<text x="34" y="{y+4}" text-anchor="end">{day}</text>')
    for r in rows:
        x=46+(r['position_bin_seconds']+60)/maxx*526
        y=20+(r['day']-1)*195/max(1,maxy-1)
        radius=min(14,3+r['messages']**.5*1.2)
        parts.append(f'<circle cx="{x}" cy="{y}" r="{radius}" fill="#0f766e" opacity=".55"><title>Ngày {r["day"]}, phút {r["position_bin_seconds"]//60}–{r["position_bin_seconds"]//60+2}: {r["messages"]} tin</title></circle>')
    parts.append('</svg>')
    return ''.join(parts)


def main():
    d=json.loads((OUT/'dashboard-data.json').read_text(encoding='utf-8'))
    s=d['summary']; lab=json.loads((OUT/'label-summary.json').read_text(encoding='utf-8'))
    active=s['active']; v=s['video']; ai=s['ai']; n=s['notebook']; ret=s['retention']; ns=s['north_star']['weekly_same_lesson']
    cards=[
        ('Người hoạt động',str(active),f'{active}/{s["accounts"]["clean"]} tài khoản lớp xác định',f'{pct(active,s["accounts"]["clean"])} có dấu vết trong kỳ','Output · 17–30/11'),
        ('Có video đạt ≥80%',pct(v['complete_users'],active),f'{v["complete_users"]}/{active} người hoạt động',f'{v["complete_pairs"]}/{v["valid_pairs"]} cặp người × video đạt ngưỡng','Proxy · chưa chứng minh hiểu bài'),
        ('Chat ngoài mẫu có sẵn',pct(ai['typed_users'],active),f'{ai["typed_users"]}/{active} người hoạt động',f'Tính cả mẫu: {ai["users"]}/{active} = {pct(ai["users"],active)}','Output · chưa loại tin ngoài bài'),
        ('Viết Sổ hiểu bài',pct(n['writers'],active),f'{n["writers"]}/{active} người hoạt động',f'Mở sổ: {n["opened_users"]} · Có nhận xét: {n["reviewed_users"]}','Proxy · bản viết có nội dung'),
        ('Quay lại tuần 1',pct(ret['retained'],ret['eligible']),f'{ret["retained"]}/{ret["eligible"]} người đủ 14 ngày theo dõi',f'Loại {ret["censored"]} người chưa đủ kỳ','Output · cohort từ 07/10'),
        ('Học + tự giải thích / tuần',str(ns[-1]['users']),f'{ns[-1]["start"][8:] }–30/11 · số người duy nhất',f'Tuần 17–23/11: {ns[0]["users"]} người','North Star proxy · cùng ngày học'),
    ]
    cards_html=''.join(f'<article class="kpi"><div class="label">{a}</div><strong>{b}</strong><p>{c}</p><div class="comparison">{e}</div><small>{f}</small></article>' for a,b,c,e,f in cards)
    reach=svg_chart([[r['users_reaching'] for r in d['reach']]],['#0f766e'],['Người có đoạn phát chạm mốc'],[f'{r["position_pct"]}%' for r in d['reach']], 'Người có dấu vết phát tại từng vị trí')
    notebook=svg_chart([[r[k] for r in d['daily']] for k in ['opened_notebook','writers','repeat_feedback']],['#94a3b8','#0f766e','#c87939'],['Mở sổ','Viết ý mới','Nhận xét lần ≥2'],[r['date'][8:] for r in d['daily']], 'Người dùng Sổ hiểu bài mỗi ngày')
    daily=svg_chart([[r['active'] for r in d['daily']]],['#385a88'],['Người hoạt động/ngày'],[r['date'][8:] for r in d['daily']], 'Người hoạt động theo ngày',height=220)
    segment_rows=''.join(f'<tr><td><b>{r["segment"]}</b><small>{r["median_days"]:g} ngày hoạt động · trung vị</small></td><td>{r["users"]}<small>{r["pct_active"]:.1f}% của {active}</small></td><td>{r["complete_users"]}/{r["users"]}<small>{r["complete_rate"]:.1f}%</small></td><td>{r["typed_messages"]}<small>{r["typed_users"]} người · ngoài mẫu</small></td><td>{r["writers"]}<small>{r["entry_count"]} ý đã viết</small></td></tr>' for r in s['segments'])
    label_names=['Cộc lốc','Ngoài bài','Bấm nút / nghi chép','Đáp ngắn','Tự hỏi','Hỏi sâu','Nêu ý riêng']
    labelbars=bars([lab['labels_A'].get(k,0) for k in LABEL_A],label_names,['#a7b4c5','#a7b4c5','#d4a16b','#94a3b8','#385a88','#0f766e','#075b55'])
    page=f'''<!doctype html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Preclass · Product Metrics · Moon</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f1f4f7;color:#172b42;font:15px/1.5 'Segoe UI',Arial,sans-serif}}main{{max-width:1360px;margin:auto;padding:30px 40px}}header{{background:#172e47;color:white;padding:30px 36px;border-radius:16px;display:flex;justify-content:space-between;gap:40px}}.eyebrow{{text-transform:uppercase;font-size:12px;letter-spacing:2px;color:#9bc7cd}}h1{{font-size:35px;margin:7px 0 6px;letter-spacing:-1px}}header p{{margin:0;max-width:700px;color:#d4e2ec}}header .stamp{{white-space:nowrap;text-align:right;font-size:13px;color:#d0dde7}}.verdict{{margin:18px 0 24px;border-left:4px solid #c87939;background:#fff6e9;padding:15px 20px;border-radius:5px;font-size:16px}}.section-label{{display:flex;align-items:baseline;justify-content:space-between;margin:25px 0 12px}}h2{{margin:0;font-size:21px;letter-spacing:-.4px}}.muted{{color:#66788d;font-size:13px}}.kpis{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}}.kpi{{background:#fff;border:1px solid #dfe6ee;border-radius:12px;padding:19px 22px;min-height:173px}}.kpi .label{{font-size:14px;font-weight:600;color:#53687e}}.kpi strong{{display:block;font-size:37px;line-height:1.2;letter-spacing:-1px;color:#0c6a64;margin:7px 0}}.kpi p{{margin:0;font-size:13px}}.comparison{{font-size:12px;color:#53687e;margin-top:7px}}small{{display:block;color:#718197;font-size:11px;line-height:1.5}}.grid{{display:grid;grid-template-columns:1fr 1fr;gap:16px}}.panel{{background:white;border:1px solid #dfe6ee;padding:20px 22px;border-radius:12px}}h3{{font-size:16px;margin:0 0 4px}}.panel>p{{font-size:12px;color:#60758c;margin:0 0 12px}}svg{{display:block;width:100%;height:auto}}svg text{{font-family:'Segoe UI',sans-serif;font-size:11px;fill:#6b7e94}}.legend{{display:flex;gap:16px;font-size:11px;flex-wrap:wrap;color:#64758b}}.legend i{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:5px}}.footnote{{font-size:11px;color:#718197;margin-top:10px}}.barrow{{display:grid;grid-template-columns:135px 1fr 30px;gap:10px;align-items:center;font-size:12px;margin:12px 0}}.track{{height:11px;background:#edf2f5;border-radius:5px;overflow:hidden}}.track>div{{height:100%;border-radius:5px}}.barrow b{{text-align:right}}table{{width:100%;border-collapse:collapse;font-size:13px}}th{{text-align:left;color:#64778d;font-size:11px;text-transform:uppercase;letter-spacing:.5px;padding:12px 10px;border-bottom:1px solid #dbe4ec}}td{{padding:14px 10px;border-bottom:1px solid #edf1f5}}.insights{{display:grid;grid-template-columns:repeat(3,1fr);gap:15px;margin-top:17px}}.insight{{background:#e6efef;border-radius:10px;padding:17px 20px;font-size:13px}}.insight b{{display:block;margin-bottom:5px}}footer{{font-size:11px;color:#718197;margin-top:20px;border-top:1px solid #dae3eb;padding-top:12px}}@media(max-width:900px){{main{{padding:18px}}.kpis,.grid,.insights{{grid-template-columns:1fr}}header{{display:block}}header .stamp{{text-align:left;margin-top:15px}}table{{font-size:11px}}}}@media print{{body{{background:white}}main{{max-width:none;padding:0}}.panel,.kpi{{break-inside:avoid}}}}
</style></head><body><main>
<header><div><div class="eyebrow">PRECLASS / PRODUCT METRICS</div><h1>Hoạt động đã có. Hiểu bài cần đo thêm.</h1><p>Video, trợ giảng AI và Sổ hiểu bài: theo dõi hành vi nhận giá trị, kiểm tra cách đếm và chọn điểm đầu tư tiếp theo.</p></div><div class="stamp"><b>MOON · LAB NGÀY 20</b><br>17–30/11/2026<br>Giờ Việt Nam · UTC+7<br>Bản dữ liệu 30/11/2026</div></header>
<div class="verdict"><b>Kết luận:</b> Chưa đủ chứng cứ khẳng định hiểu bài tăng. Ưu tiên sửa câu trả lời sai nhu cầu và dẫn người học từ xem sang tự giải thích.</div>
<div class="section-label"><h2>A. Tổng quan</h2><span class="muted">Tỷ lệ luôn ghi mẫu số · đã loại nhóm nội bộ và tách lớp chưa rõ</span></div><section class="kpis">{cards_html}</section>
<div class="section-label"><h2>B. Ba tính năng, ba câu hỏi</h2><span class="muted">Chạm mốc video ≠ hiểu bài · Tự viết ≠ hỏi sâu</span></div>
<section class="grid">
<article class="panel"><h3>Video · Ai còn có dấu vết phát ở từng mốc?</h3><p>{v['users']} người mở / có log video · {v['valid_pairs']} cặp có độ dài xác định</p>{reach}<div class="footnote">Chỉ tính đoạn đã phát chạm vị trí, có khử trùng. Tua có thể làm đường không đơn điệu; đây không phải đường sống sót hay bằng chứng chú ý.</div></article>
<article class="panel"><h3>AI · Câu hỏi tập trung ở đâu trong bài?</h3><p>Trục dọc: ngày học · trục ngang: phút trong video · cỡ chấm: số tin trong ô 2 phút</p>{heatmap(d['ai_heatmap'])}<div class="footnote">{ai['position_known']}/{ai['messages']} tin có vị trí; không nối trực tiếp mã video chat với danh mục. Độ trễ p95: {ai['delay_p95_ms']/1000:.2f}s.</div></article>
<article class="panel"><h3>Sổ hiểu bài · Từ mở sổ đến viết</h3><p>{n['opened_users']} người mở · {n['writers']} người viết · {n['repeat_feedback_users']} người nhờ nhận xét ≥2 lần</p>{notebook}<div class="footnote">Mỗi người tính một lần/ngày. Nhận xét lần ≥2 chỉ là proxy thử lại; bản xuất không giữ các phiên bản văn bản.</div></article>
<article class="panel"><h3>AI · Có bao nhiêu tin thật sự đào sâu?</h3><p>Mẫu 300/2.049 tin toàn lịch sử · seed 20 · nhóm đã duyệt nhãn AI; chưa có đánh giá độc lập</p>{labelbars}<div class="footnote">Hỏi sâu + nêu ý riêng: {sum(lab['labels_A'].get(k,0) for k in ['hoi_sau','neu_y_rieng'])}/300. Phân bố này khác kỳ KPI; không dùng để xếp từng người.</div></article>
</section>
<div class="section-label"><h2>C. Người dùng khác nhau thế nào?</h2><span class="muted">Nhóm loại trừ nhau · tổng = {active} người</span></div>
<article class="panel"><table><thead><tr><th>Nhóm</th><th>Quy mô</th><th>Có video ≥80%</th><th>Tin ngoài mẫu</th><th>Người viết sổ</th></tr></thead><tbody>{segment_rows}</tbody></table><div class="footnote">Ghé qua: 1–2 ngày. Học đều: ≥3 ngày, chưa đạt điều kiện chủ động. Học chủ động: ≥3 ngày và (≥5 tin ngoài mẫu hoặc ≥2 reply hoặc ≥2 ý sổ kèm nhận xét). So sánh độ hoàn thành video vì chỉ số này không dùng để chia nhóm.</div></article>
<section class="insights"><div class="insight"><b>01 / Hỏi AI và xem video có liên hệ</b>Nhóm có tin ngoài mẫu: 49/79 có video đạt ngưỡng; nhóm còn lại: 60/235. Chưa suy được AI gây ra khác biệt.</div><div class="insight"><b>02 / Nút thắt nằm sau mở sổ</b>25/113 người mở sổ có viết ({pct(25,113)}). Thử một câu tự giải thích ngay sau video, kèm ví dụ câu trả lời mong đợi.</div><div class="insight"><b>03 / Chủ động cần đi cùng hỗ trợ đúng</b>Log có trường hợp hỏi thuật ngữ trong bài nhưng AI từ chối. Đo hiểu lại sau câu trả lời trước khi tăng số lượt chat.</div></section>
<footer>Nguồn: 01–08 trong data/; mã tính tại work/scripts/; quy tắc tại work/2-metrics-dashboard.md. Nguồn HTML chỉ chứa số tổng hợp, không chứa hội thoại hay mã người học. Các số là mô tả quan sát; chưa có điểm hiểu bài trước/sau hay lịch buổi lớp.</footer>
</main></body></html>'''
    dest=WORK/'dashboard';dest.mkdir(exist_ok=True)
    (dest/'dashboard.html').write_text(page,encoding='utf-8',newline='\n')
    print(f'Created {dest/"dashboard.html"}')


if __name__=='__main__':main()
