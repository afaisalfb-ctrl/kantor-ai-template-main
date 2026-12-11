import json, glob, datetime, re
from pathlib import Path
BASE = Path("/Users/a.faisal/kantor-ai-template-main/src")
HIST_DIR = Path("/Users/a.faisal/.hermes/profiles/data-analyst/reports/jira-sprint6")
full_files = sorted(glob.glob(str(HIST_DIR / "*-full.json")))
latest_full = full_files[-1] if full_files else None
issues = json.loads(Path(latest_full).read_text()) if latest_full else []
m = re.search(r"(\d{4}-\d{2}-\d{2})", latest_full) if latest_full else None
jira_date = m.group(1) if m else "unknown"
def cat_of(i):
    return i.get("cat") or i.get("category") or i.get("status") or ""
todo = sum(1 for i in issues if cat_of(i) == "To Do")
inprog = sum(1 for i in issues if cat_of(i) in ("In Progress", "In-Progress"))
done = sum(1 for i in issues if cat_of(i) == "Done")
hist_files = sorted(glob.glob(str(HIST_DIR / "daily-jira-*.html")))
hist_dates = []
for f in hist_files:
    mm = re.search(r"(\d{4}-\d{2}-\d{2})", f)
    if mm: hist_dates.append(mm.group(1))
def build(periode, total_hari, total_issue, note):
    return {
        "faisal": {"ringkasan": f"Proyek SCRUM {periode}: {total_issue} issue dari Jira {jira_date} - Done {done}/{total_issue} ({done*100//total_issue if total_issue else 0}%). {note}", "menunggu": [f"Review {total_issue} issue SCRUM - {periode}"], "angka": [{"label": "Total issue", "nilai": f"{total_issue} issue"}, {"label": "Done", "nilai": f"{done} issue"}, {"label": "To Do", "nilai": f"{todo} issue"}, {"label": "In Progress", "nilai": f"{inprog} issue"}, {"label": "Data Jira", "nilai": f"{len(hist_dates)} file harian"}, {"label": "Periode", "nilai": f"{total_hari} hari"}]},
        "ina": {"ringkasan": f"PM - Jira {jira_date}: {total_issue} issue SCRUM, {done} Done, {todo} To Do, {inprog} In Progress.", "menunggu": ["Cek data Jira hari ini"], "angka": [{"label": "Data Jira", "nilai": f"{jira_date}"}]},
        "budi": {"ringkasan": f"IT Dev - {inprog} In Progress, {todo} To Do, {done} Done dari Jira.", "menunggu": ["Review hasil development hari ini"], "angka": [{"label": "Task dev", "nilai": f"{total_issue} task"}]},
        "ian": {"ringkasan": "Design - Belum ada issue Design di Jira SCRUM latest Unassigned.", "menunggu": ["Mapping assignee Jira ke agen Design"], "angka": [{"label": "Desain selesai", "nilai": "0 - belum ter-mapping"}]},
        "jojo": {"ringkasan": f"Analys - {len(hist_dates)} file harian Jira tersedia: {', '.join(hist_dates[-3:])}", "menunggu": ["Setujui hasil analisa kebutuhan"], "angka": [{"label": "File harian", "nilai": f"{len(hist_dates)} file"}]},
        "_periode": periode,
        "_generated": datetime.datetime.now().isoformat(),
        "_source": f"{Path(latest_full).name if latest_full else 'none'} {jira_date} + {len(hist_dates)} file daily-jira",
        "_jira_issues": [i["key"] for i in issues],
        "_counts": {"total": total_issue, "done": done, "todo": todo, "inprog": inprog},
    }
daily = build("DAILY - HARI INI", 1, len(issues), "Data Jira terbaru.")
weekly = build("WEEKLY - 7 HARI TERAKHIR", 7, len(issues), f"History tersedia {len(hist_dates)} hari, bukan 7 hari penuh.")
monthly = build("MONTHLY - 30 HARI TERAKHIR", 30, len(issues), f"History tersedia {len(hist_dates)} hari, bukan 30 hari penuh.")
(BASE / "laporan.json").write_text(json.dumps(daily, indent=2, ensure_ascii=False))
(BASE / "laporan-weekly.json").write_text(json.dumps(weekly, indent=2, ensure_ascii=False))
(BASE / "laporan-monthly.json").write_text(json.dumps(monthly, indent=2, ensure_ascii=False))
print(f"OK daily={len(issues)} issue, done={done}, todo={todo}, inprog={inprog}, history={len(hist_dates)} hari, jira_date={jira_date}")
print(f"Hist: {hist_dates}")
print(f"Source: {latest_full}")
