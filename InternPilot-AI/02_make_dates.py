import csv
from datetime import date, timedelta
from project_config import load_config, BASE_DIR

def main():
    cfg=load_config(); start=date.fromisoformat(cfg["internship"]["start_date"]); end=date.fromisoformat(cfg["internship"]["end_date"]); existing=set(cfg.get("portal",{}).get("existing_entry_dates",[])); path=BASE_DIR/"date_tracker.csv"
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["Date","Status"]); w.writeheader(); d=start
        while d<=end:
            s=d.isoformat(); w.writerow({"Date":s,"Status":"Already Exists" if s in existing else "Not Checked"}); d+=timedelta(days=1)
    print(f"Date tracker saved: {path}")
if __name__=="__main__": main()
