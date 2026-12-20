import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

D = json.load(open("/home/user/eng/data.json"))
weeks, days, phases = D["weeks"], D["days"], D["phases"]

F = "Arial"
H = Font(name=F, bold=True, color="FFFFFF")
HF = PatternFill("solid", fgColor="1F4E79")
B = Font(name=F)
WR = Alignment(wrap_text=True, vertical="top")
thin = Side(style="thin", color="D0D7E2")
BOX = Border(top=thin, bottom=thin, left=thin, right=thin)
YEL = PatternFill("solid", fgColor="FFF2CC")
GRN = PatternFill("solid", fgColor="D9F2D9")

wb = Workbook()
ov = wb.active; ov.title = "Tổng quan"
cal = wb.create_sheet("Lịch học")
rd = wb.create_sheet("Lộ trình 52 tuần")
vo = wb.create_sheet("Từ vựng")

def header(ws, row, cols, widths):
    for i, (c, wd) in enumerate(zip(cols, widths), 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = H; cell.fill = HF; cell.alignment = Alignment(wrap_text=True, vertical="center")
        ws.column_dimensions[get_column_letter(i)].width = wd
    ws.freeze_panes = ws.cell(row=row+1, column=1)

# ---- Lịch học
N = len(days)
header(cal, 1, ["Ngày", "Thứ", "Tuần", "Giai đoạn", "Chủ đề tuần", "Loại buổi", "Nội dung học (30 phút)", "Từ vựng hôm nay", "Đã học", "Ghi chú"],
       [12, 8, 7, 11, 26, 20, 70, 40, 9, 24])
for r, d in enumerate(days, 2):
    w = weeks[d["w"]-1]
    steps = d["steps"]
    content = f"5' {steps[0]}\n10' {steps[1]}\n10' {steps[2]}\n5' {steps[3]}"
    row = [f"='Tổng quan'!$C$4+{d['i']}", f'=CHOOSE(WEEKDAY(A{r},2),"T2","T3","T4","T5","T6","T7","CN")', d["w"], f"GĐ {w['ph']}",
           w["t"], d["type"], content, ", ".join(d["words"]) if d["d"] != 6 else "Toàn bộ từ của tuần", False, None]
    for c, v in enumerate(row, 1):
        cell = cal.cell(row=r, column=c, value=v); cell.font = B; cell.alignment = WR; cell.border = BOX
    cal.cell(row=r, column=1).number_format = "dd/mm/yyyy"
    cal.cell(row=r, column=9).alignment = Alignment(horizontal="center", vertical="top")
last = N + 1
cal.conditional_formatting.add(f"A2:J{last}", FormulaRule(formula=["$I2=TRUE"], fill=GRN))
cal.conditional_formatting.add(f"A2:J{last}", FormulaRule(formula=["$A2=TODAY()"], fill=YEL, font=Font(bold=True)))
cal.auto_filter.ref = f"A1:J{last}"

# ---- Lộ trình 52 tuần
header(rd, 1, ["Tuần", "Bắt đầu", "Giai đoạn", "Chủ đề", "Phát âm", "Ngữ pháp", "Buổi đã học", "Hoàn thành"],
       [7, 12, 26, 28, 44, 52, 11, 11])
for r, w in enumerate(weeks, 2):
    row = [w["n"], f"='Tổng quan'!$C$4+{(w['n']-1)*7}", phases[str(w["ph"])], w["t"], w["p"],
           f"1) {w['g1']['n']}\n2) {w['g2']['n']}",
           f"=COUNTIFS('Lịch học'!$C:$C,A{r},'Lịch học'!$I:$I,TRUE)", f"=G{r}/7"]
    for c, v in enumerate(row, 1):
        cell = rd.cell(row=r, column=c, value=v); cell.font = B; cell.alignment = WR; cell.border = BOX
    rd.cell(row=r, column=2).number_format = "dd/mm/yyyy"
    rd.cell(row=r, column=8).number_format = "0%"
rd.conditional_formatting.add("A2:H53", FormulaRule(formula=["$H2>=1"], fill=GRN))

# ---- Từ vựng
header(vo, 1, ["Tuần", "Chủ đề", "Tiếng Anh", "Nghĩa", "Đã thuộc"], [7, 28, 24, 30, 10])
r = 2
for w in weeks:
    for en, vi in w["words"]:
        for c, v in enumerate([w["n"], w["t"], en, vi, False], 1):
            cell = vo.cell(row=r, column=c, value=v); cell.font = B; cell.border = BOX
        vo.cell(row=r, column=5).alignment = Alignment(horizontal="center")
        r += 1
vlast = r - 1
vo.conditional_formatting.add(f"A2:E{vlast}", FormulaRule(formula=["$E2=TRUE"], fill=GRN))
vo.auto_filter.ref = f"A1:E{vlast}"

# ---- Tổng quan
ov.column_dimensions["A"].width = 3
ov.column_dimensions["B"].width = 34
ov.column_dimensions["C"].width = 18
ov.column_dimensions["D"].width = 16
ov.column_dimensions["E"].width = 16
ov.column_dimensions["F"].width = 14
t = ov["B1"]; t.value = "Kế hoạch học tiếng Anh 30 phút mỗi ngày"; t.font = Font(name=F, bold=True, size=18, color="1F4E79")
ov["B2"].value = "Ô màu vàng là ô bạn nhập. Mọi số liệu khác tự tính từ cột Đã học."; ov["B2"].font = Font(name=F, italic=True, color="666666")
def kv(row, k, v, fmt=None, inp=False):
    a = ov.cell(row=row, column=2, value=k); a.font = Font(name=F, bold=inp)
    b = ov.cell(row=row, column=3, value=v); b.font = Font(name=F, bold=True, size=12, color="0000FF" if inp else "000000")
    if inp: b.fill = YEL
    if fmt: b.number_format = fmt
    a.border = BOX; b.border = BOX
kv(4, "Ngày bắt đầu (nên là thứ Hai)", None, "dd/mm/yyyy", inp=True)
from datetime import date
ov["C4"].value = date(2026, 12, 21)
kv(5, "Giờ học cố định mỗi ngày", "20:30", inp=True)
kv(7, "Hôm nay", "=TODAY()", "dd/mm/yyyy")
kv(8, "Tổng số buổi", f"=COUNTA('Lịch học'!A2:A{last})", "0")
kv(9, "Số buổi đến hôm nay", f"=MAX(0,MIN(C8,C7-C4+1))", "0")
kv(10, "Số buổi đã học", f"=COUNTIF('Lịch học'!I2:I{last},TRUE)", "0")
kv(11, "Số buổi đang nợ", "=MAX(0,C9-C10)", "0")
kv(12, "Tỉ lệ đi học đúng lịch", "=IF(C9=0,0,MIN(1,C10/C9))", "0%")
kv(13, "Hoàn thành cả lộ trình", "=IF(C8=0,0,C10/C8)", "0.0%")
kv(14, "Tuần hiện tại", "=IF(C9=0,1,MIN(52,INT((C9-1)/7)+1))", "0")
kv(15, "Chủ đề tuần này", "=INDEX('Lộ trình 52 tuần'!D2:D53,C14)")
kv(16, "Từ vựng đã thuộc", f"=COUNTIF('Từ vựng'!E2:E{vlast},TRUE)&\" / \"&COUNTA('Từ vựng'!C2:C{vlast})")
ov.conditional_formatting.add("C11", FormulaRule(formula=["$C$11>0"], font=Font(color="C00000", bold=True)))

ov["B18"].value = "Tiến độ theo giai đoạn"; ov["B18"].font = Font(name=F, bold=True, size=13, color="1F4E79")
for c, v in enumerate(["Giai đoạn", "Tuần", "Buổi đã học", "Tổng buổi", "Hoàn thành"], 2):
    cell = ov.cell(row=19, column=c, value=v); cell.font = H; cell.fill = HF
rng = {1: (1, 8), 2: (9, 17), 3: (18, 35), 4: (36, 52)}
for i, (ph, (a, b)) in enumerate(rng.items(), 20):
    vals = [phases[str(ph)], f"Tuần {a}–{b}",
            f"=COUNTIFS('Lịch học'!$C$2:$C${last},\">=\"&{a},'Lịch học'!$C$2:$C${last},\"<=\"&{b},'Lịch học'!$I$2:$I${last},TRUE)",
            f"=COUNTIFS('Lịch học'!$C$2:$C${last},\">=\"&{a},'Lịch học'!$C$2:$C${last},\"<=\"&{b})",
            f"=IF(E{i}=0,0,D{i}/E{i})"]
    for c, v in enumerate(vals, 2):
        cell = ov.cell(row=i, column=c, value=v); cell.font = B; cell.border = BOX
    ov.cell(row=i, column=6).number_format = "0%"

ov["B25"].value = "Khung 30 phút mỗi buổi"; ov["B25"].font = Font(name=F, bold=True, size=13, color="1F4E79")
for i, (a, b) in enumerate([("5 phút", "Ôn từ vựng cũ (flashcard, Anki)"), ("10 phút", "Học bài mới: phát âm, từ vựng hoặc ngữ pháp"),
                             ("10 phút", "Nghe và nhại lại (shadowing)"), ("5 phút", "Nói hoặc viết 3 đến 5 câu với nội dung vừa học")], 26):
    ov.cell(row=i, column=2, value=a).font = Font(name=F, bold=True); ov.cell(row=i, column=3, value=b).font = B

ov["B31"].value = "Lịch trong tuần"; ov["B31"].font = Font(name=F, bold=True, size=13, color="1F4E79")
for i, (a, b) in enumerate([("Thứ 2, 4", "Phát âm và 10 từ mới"), ("Thứ 3, 5", "Ngữ pháp và đặt câu"), ("Thứ 6", "10 từ mới và viết đoạn ngắn"),
                             ("Thứ 7", "Nghe video ngắn, nói với AI"), ("Chủ nhật", "Ôn cả tuần, tự kiểm tra")], 32):
    ov.cell(row=i, column=2, value=a).font = Font(name=F, bold=True); ov.cell(row=i, column=3, value=b).font = B

ov["B38"].value = "Quy tắc kỷ luật"; ov["B38"].font = Font(name=F, bold=True, size=13, color="1F4E79")
for i, s in enumerate(["Học đúng giờ cố định ở ô C5, mỗi ngày, kể cả khi chỉ có 10 phút.",
                       "Không để Số buổi đang nợ lớn hơn 2. Nợ thì học bù vào Chủ nhật.",
                       "Không bỏ 2 ngày liên tiếp.",
                       "Học xong thì tích ngay cột Đã học ở tab Lịch học."], 39):
    ov.cell(row=i, column=2, value=s).font = B

wb.save("/mnt/project-files/english-plan/Ke-hoach-hoc-tieng-Anh.xlsx")
print("ok", last, vlast)
