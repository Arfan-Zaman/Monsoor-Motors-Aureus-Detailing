"""Build a Meta Messenger-campaign lead tracker workbook (Monsoor Motors).

Sheets: Dashboard, Leads, Daily Insights, Settings & Rules.
Usage:
  /opt/miniconda3/bin/python -I Tools/build_lead_tracker.py OUT.xlsx \
      --campaign "Dec Special" --start 2026-12-17 --end 2026-12-31 \
      --ads "Cars <$5K" "SUVs <$10K" \
      --cars "2006 Honda Jazz" "2009 Honda Accord" ...
"""
import argparse
import datetime as dt

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

NAVY, ORANGE, LIGHT, WHITE = "0F2747", "FF5F15", "EEF2F8", "FFFFFF"
HFONT = Font(name="Montserrat", bold=True, color=WHITE, size=11)
BFONT = Font(name="Montserrat", size=10)
TFONT = Font(name="Montserrat", bold=True, color=NAVY, size=16)
SFONT = Font(name="Montserrat", bold=True, color=NAVY, size=11)
HFILL = PatternFill("solid", fgColor=NAVY)
AFILL = PatternFill("solid", fgColor=ORANGE)
LFILL = PatternFill("solid", fgColor=LIGHT)
thin = Side(style="thin", color="C9D2E0")
BOX = Border(left=thin, right=thin, top=thin, bottom=thin)

STATUSES = ["New", "Contacted", "Booked", "Visited / test drive", "Deposit",
            "Sold", "Lost", "Not interested", "No reply"]
SOURCES = ["Messenger – automated chat", "Messenger – free chat", "Phone call",
           "Walk-in (saw ad)", "Other"]
WHEN = ["Today or tomorrow", "This weekend", "Next week", "Just looking for now", "Not answered"]
BUDGET = ["Under $5,000", "$5,000 – $10,000", "$10,000 – $20,000", "$20,000+", "Not answered"]


def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font, cell.fill, cell.border = HFONT, HFILL, BOX
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        if widths:
            ws.column_dimensions[get_column_letter(i)].width = widths[i - 1]
    ws.row_dimensions[row].height = 32


def dv_list(ws, items, rng):
    dv = DataValidation(type="list", formula1='"' + ",".join(items) + '"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(rng)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--campaign", required=True)
    ap.add_argument("--start", required=True)
    ap.add_argument("--end", required=True)
    ap.add_argument("--ads", nargs="+", required=True)
    ap.add_argument("--cars", nargs="+", required=True)
    ap.add_argument("--budget-usd", type=float, default=15.0)
    a = ap.parse_args()
    start = dt.date.fromisoformat(a.start)
    end = dt.date.fromisoformat(a.end)
    days = (end - start).days + 1
    cars = a.cars + ["Something else – show me other cars"]
    N = 400  # lead rows

    wb = Workbook()

    # ---------- Settings & Rules ----------
    st = wb.active
    st.title = "Settings & Rules"
    st.column_dimensions["A"].width = 44
    st.column_dimensions["B"].width = 22
    st.column_dimensions["C"].width = 70
    st["A1"] = f"{a.campaign} – settings and media-buyer rules"
    st["A1"].font = TFONT
    rows = [
        ("Ad account currency", "USD", "Meta bills this account in US dollars."),
        ("USD → AUD rate (update weekly)", 1.55, "Type today's rate. Used to show spend in AUD."),
        ("Daily budget (USD)", a.budget_usd, "Campaign budget, shared by both ads."),
        ("Target cost per conversation (AUD)", 8, "Messenger conversations started. Review after 3 days."),
        ("Max cost per conversation before action (AUD)", 15, "Above this for 2 days in a row: change creative or postcodes."),
        ("Target reply time (minutes)", 5, "Leads answered inside 5 minutes convert far better. Reply 8 am – 9 pm."),
        ("Campaign dates", f"{start:%d %b} – {end:%d %b %Y}", "Ads run 8 am – 9 pm Perth time only."),
    ]
    for i, (k, v, n) in enumerate(rows, 3):
        st.cell(row=i, column=1, value=k).font = SFONT
        c = st.cell(row=i, column=2, value=v)
        c.font, c.fill, c.border = BFONT, LFILL, BOX
        st.cell(row=i, column=3, value=n).font = BFONT
    r = 3 + len(rows) + 1
    st.cell(row=r, column=1, value="Daily routine (media buyer)").font = SFONT
    routine = [
        "1. Every 2 hours (8 am – 9 pm): open Meta Business Suite inbox, reply to every new chat. Log each lead in the Leads tab.",
        "2. Each morning: copy yesterday's numbers from Ads Manager into Daily Insights (or let the daily Claude task do it).",
        "3. Day 3: compare the two ads. Do not pause either before US$20 spend each – let Meta learn.",
        "4. If one ad gets 2x cheaper conversations for 2 days, Meta already moves budget to it (campaign budget). Leave it.",
        "5. If cost per conversation stays above the max for 2 days: swap the image for the 1:1 version or test a new hook – do not raise the budget.",
        "6. Frequency above 3 in 7 days = people have seen it too often: refresh the creative.",
        "7. Never edit an ad more than once in 48 hours – each edit resets Meta's learning.",
        "8. Every lead gets a 2nd follow-up within 24 h and a 3rd within 72 h before marking 'No reply'.",
        "9. Ask every lead: other cars in stock, trade-in, and best time to call. Nobody is disqualified.",
    ]
    for i, t in enumerate(routine, r + 1):
        st.cell(row=i, column=1, value=t).font = BFONT
        st.merge_cells(start_row=i, start_column=1, end_row=i, end_column=3)
        st.cell(row=i, column=1).alignment = Alignment(wrap_text=True, vertical="top")
        st.row_dimensions[i].height = 30
    rate = "'Settings & Rules'!$B$4"
    target = "'Settings & Rules'!$B$6"
    maxc = "'Settings & Rules'!$B$7"

    # ---------- Leads ----------
    ld = wb.create_sheet("Leads")
    cols = ["#", "Date", "Time", "Name", "Phone", "Ad", "Car wanted", "When to visit", "Budget",
            "Source", "Status", "First reply (mins)", "Next follow-up", "Owner", "Sale value (AUD)", "Notes"]
    widths = [5, 12, 9, 20, 15, 14, 30, 20, 18, 26, 20, 12, 14, 12, 14, 45]
    header(ld, 1, cols, widths)
    ld.freeze_panes = "B2"
    for rr in range(2, N + 2):
        ld.cell(row=rr, column=1, value=f'=IF(D{rr}="","",ROW()-1)')
        for cc in range(1, len(cols) + 1):
            cell = ld.cell(row=rr, column=cc)
            cell.font, cell.border = BFONT, BOX
        ld.cell(row=rr, column=2).number_format = "dd/mm/yyyy"
        ld.cell(row=rr, column=13).number_format = "dd/mm/yyyy"
        ld.cell(row=rr, column=15).number_format = '"$"#,##0'
    last = N + 1
    dv_list(ld, a.ads + ["Other / organic"], f"F2:F{last}")
    dv_list(ld, cars, f"G2:G{last}")
    dv_list(ld, WHEN, f"H2:H{last}")
    dv_list(ld, BUDGET, f"I2:I{last}")
    dv_list(ld, SOURCES, f"J2:J{last}")
    dv_list(ld, STATUSES, f"K2:K{last}")
    colour = {"New": "FFD6CC", "Contacted": "FFF1C2", "Booked": "D6E8FF", "Visited / test drive": "C9E4FF",
              "Deposit": "D9F2D0", "Sold": "A8E6A1", "Lost": "E0E0E0", "Not interested": "E0E0E0",
              "No reply": "EDEDED"}
    for s, col in colour.items():
        ld.conditional_formatting.add(f"K2:K{last}", CellIsRule(operator="equal", formula=[f'"{s}"'],
                                      fill=PatternFill("solid", fgColor=col)))
    ld.conditional_formatting.add(f"L2:L{last}", FormulaRule(
        formula=[f"AND(L2<>\"\",L2>'Settings & Rules'!$B$8)"], fill=PatternFill("solid", fgColor="FFC7B8")))
    ld.conditional_formatting.add(f"M2:M{last}", FormulaRule(
        formula=['AND(M2<>"",M2<=TODAY(),K2<>"Sold",K2<>"Lost",K2<>"Not interested")'],
        fill=PatternFill("solid", fgColor="FFE08A")))

    # ---------- Daily Insights ----------
    di = wb.create_sheet("Daily Insights")
    cols = ["Date", "Spend (USD)", "Spend (AUD)", "Impressions", "Reach", "Frequency",
            "Conversations started", "Cost / conversation (AUD)", "Leads (chat completed)", "Cost / lead (AUD)",
            "Booked", "Sold", "Cars <$5K conv.", "SUVs <$10K conv.", "Health", "Action taken"]
    widths = [12, 12, 12, 13, 11, 11, 14, 15, 14, 13, 9, 8, 12, 12, 26, 40]
    header(di, 1, cols, widths)
    di.freeze_panes = "B2"
    for i in range(days):
        rr = i + 2
        di.cell(row=rr, column=1, value=start + dt.timedelta(days=i)).number_format = "ddd dd/mm"
        di.cell(row=rr, column=3, value=f'=IF(B{rr}="","",B{rr}*{rate})').number_format = '"$"#,##0.00'
        di.cell(row=rr, column=2).number_format = '"US$"#,##0.00'
        di.cell(row=rr, column=6, value=f'=IF(OR(D{rr}="",E{rr}="",E{rr}=0),"",D{rr}/E{rr})').number_format = "0.00"
        di.cell(row=rr, column=8, value=f'=IF(OR(C{rr}="",G{rr}="",G{rr}=0),"",C{rr}/G{rr})').number_format = '"$"#,##0.00'
        di.cell(row=rr, column=10, value=f'=IF(OR(C{rr}="",I{rr}="",I{rr}=0),"",C{rr}/I{rr})').number_format = '"$"#,##0.00'
        di.cell(row=rr, column=15, value=(
            f'=IF(B{rr}="","",IF(G{rr}=0,"⚠ No conversations",IF(H{rr}>{maxc},"🔴 Too expensive – act",'
            f'IF(H{rr}<={target},"🟢 On target","🟡 Watch"))))'))
        for cc in range(1, len(cols) + 1):
            di.cell(row=rr, column=cc).font = BFONT
            di.cell(row=rr, column=cc).border = BOX
    tr = days + 2
    di.cell(row=tr, column=1, value="TOTAL").font = SFONT
    for cc, f in [(2, "SUM"), (3, "SUM"), (4, "SUM"), (7, "SUM"), (9, "SUM"), (11, "SUM"), (12, "SUM"), (13, "SUM"), (14, "SUM")]:
        L = get_column_letter(cc)
        di.cell(row=tr, column=cc, value=f"={f}({L}2:{L}{tr-1})").font = SFONT
    di.cell(row=tr, column=8, value=f'=IF(G{tr}=0,"",C{tr}/G{tr})').number_format = '"$"#,##0.00'
    di.cell(row=tr, column=10, value=f'=IF(I{tr}=0,"",C{tr}/I{tr})').number_format = '"$"#,##0.00'
    di.cell(row=tr, column=3).number_format = '"$"#,##0.00'
    di.cell(row=tr, column=2).number_format = '"US$"#,##0.00'
    for cc in range(1, len(cols) + 1):
        di.cell(row=tr, column=cc).fill = LFILL

    # ---------- Dashboard ----------
    db = wb.create_sheet("Dashboard", 0)
    db.column_dimensions["A"].width = 34
    db.column_dimensions["B"].width = 18
    db.column_dimensions["C"].width = 4
    db.column_dimensions["D"].width = 34
    db.column_dimensions["E"].width = 14
    db["A1"] = f"{a.campaign} – lead dashboard"
    db["A1"].font = TFONT
    db["A2"] = "Monsoor Motors · 530 Albany Highway, Victoria Park · Updated automatically from the Leads and Daily Insights tabs"
    db["A2"].font = BFONT
    D = "'Daily Insights'"
    L = "Leads"
    kpis = [
        ("Spend so far (AUD)", f"={D}!C{tr}", '"$"#,##0.00'),
        ("Spend so far (USD)", f"={D}!B{tr}", '"US$"#,##0.00'),
        ("Conversations started", f"={D}!G{tr}", "0"),
        ("Cost per conversation (AUD)", f"={D}!H{tr}", '"$"#,##0.00'),
        ("Leads logged", f'=COUNTA({L}!D2:D{last})', "0"),
        ("Cost per lead (AUD)", f'=IF(B9=0,"",B5/B9)', '"$"#,##0.00'),
        ("Booked / visited", f'=COUNTIF({L}!K2:K{last},"Booked")+COUNTIF({L}!K2:K{last},"Visited / test drive")+COUNTIF({L}!K2:K{last},"Deposit")+COUNTIF({L}!K2:K{last},"Sold")', "0"),
        ("Cars sold", f'=COUNTIF({L}!K2:K{last},"Sold")', "0"),
        ("Sales value (AUD)", f'=SUM({L}!O2:O{last})', '"$"#,##0'),
        ("Cost per sale (AUD)", f'=IF(B12=0,"",B5/B12)', '"$"#,##0.00'),
        ("Lead → booked %", f'=IF(B9=0,"",B11/B9)', "0%"),
        ("Booked → sold %", f'=IF(B11=0,"",B12/B11)', "0%"),
        ("Leads waiting for a reply (New)", f'=COUNTIF({L}!K2:K{last},"New")', "0"),
        ("Follow-ups due today or overdue", f'=COUNTIFS({L}!M2:M{last},"<="&TODAY(),{L}!K2:K{last},"<>Sold",{L}!K2:K{last},"<>Lost",{L}!K2:K{last},"<>Not interested")', "0"),
        ("Average first-reply time (mins)", f'=IFERROR(AVERAGE({L}!L2:L{last}),"")', "0"),
    ]
    db["A4"] = "Key numbers"
    db["A4"].font = SFONT
    for i, (k, f, fmt) in enumerate(kpis, 5):
        db.cell(row=i, column=1, value=k).font = BFONT
        c = db.cell(row=i, column=2, value=f)
        c.font, c.number_format, c.fill, c.border = SFONT, fmt, LFILL, BOX
    db.conditional_formatting.add("B17", CellIsRule(operator="greaterThan", formula=["0"], fill=AFILL,
                                  font=Font(bold=True, color=WHITE)))
    db.conditional_formatting.add("B18", CellIsRule(operator="greaterThan", formula=["0"], fill=AFILL,
                                  font=Font(bold=True, color=WHITE)))

    def block(title, row, items, col_letter):
        db.cell(row=row, column=4, value=title).font = SFONT
        for j, it in enumerate(items, row + 1):
            db.cell(row=j, column=4, value=it).font = BFONT
            c = db.cell(row=j, column=5, value=f'=COUNTIF({L}!{col_letter}2:{col_letter}{last},D{j})')
            c.font, c.fill, c.border = SFONT, LFILL, BOX
        return row + len(items) + 2

    nr = block("Leads by status", 4, STATUSES, "K")
    nr = block("Leads by ad", nr, a.ads + ["Other / organic"], "F")
    nr = block("Car wanted", nr, cars, "G")
    nr = block("Budget", nr, BUDGET, "I")
    block("When they want to visit", nr, WHEN, "H")

    wb.save(a.out)
    print("saved", a.out)


if __name__ == "__main__":
    main()
