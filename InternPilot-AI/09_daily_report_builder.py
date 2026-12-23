import json
from project_config import load_config, BASE_DIR
PLAN=BASE_DIR/"planned_diaries.json"; REPORTS=BASE_DIR/"reports.json"; PROGRESS=BASE_DIR/"progress.json"
def read(path,default):
    if not path.exists(): return default
    try: return json.loads(path.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError): return default
def main():
    cfg=load_config(); plan=read(PLAN,[]); reports=read(REPORTS,[]); progress=read(PROGRESS,{})
    if not plan: print("Generate the diary plan first."); return
    seen={r.get("date") for r in reports if isinstance(r,dict)}; added=0
    for p in plan:
        d=p.get("date"); topic=p.get("topic")
        if not d or not topic or d in seen or progress.get(d) in ("Submitted","Verified"): continue
        reports.append({"date":d,"internship":cfg["internship"]["role"],"topic":topic,"work_summary":"REPLACE with work actually completed on this date.","hours_worked":"","learnings":"REPLACE with actual learnings.","skills_used":"REPLACE with skills actually used.","reference_links":"","blockers":"","status":"Draft - Needs Review"}); seen.add(d); added+=1
    REPORTS.write_text(json.dumps(reports,indent=4,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"Created {added} blank factual-review drafts. Enter actual work and hours before approval.")
if __name__=="__main__": main()
