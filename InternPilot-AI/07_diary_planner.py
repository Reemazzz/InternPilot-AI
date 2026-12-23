import json
from datetime import date, timedelta
from pathlib import Path
from project_config import load_config, BASE_DIR

OUTPUT = BASE_DIR / "planned_diaries.json"
def main():
    cfg = load_config(); start=date.fromisoformat(cfg["internship"]["start_date"]); end=date.fromisoformat(cfg["internship"]["end_date"]); topics=cfg["activities"]
    existing=[]
    if OUTPUT.exists():
        try: existing=json.loads(OUTPUT.read_text(encoding="utf-8"))
        except (json.JSONDecodeError,OSError): existing=[]
    by_date={x.get("date"):x for x in existing if isinstance(x,dict)}
    day=start; i=0
    while day<=end:
        by_date.setdefault(day.isoformat(),{"date":day.isoformat(),"topic":topics[i%len(topics)],"status":"Planned - Needs factual review"})
        day+=timedelta(days=1); i+=1
    OUTPUT.write_text(json.dumps(list(by_date.values()),indent=4,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"Created/updated {len(by_date)} planned dates in {OUTPUT.name}. Review every topic before use.")
if __name__=="__main__": main()
