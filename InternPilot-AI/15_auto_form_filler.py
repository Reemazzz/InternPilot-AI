"""Coordinate-based UI helper. Calibrate coordinates for your own screen/portal."""
import json, time, calendar
from pathlib import Path
from datetime import datetime, date
import pyautogui, pyperclip
from project_config import load_config, BASE_DIR
REPORT_FILE=BASE_DIR/"reports.json"; PROGRESS_FILE=BASE_DIR/"progress.json"
pyautogui.FAILSAFE=True; pyautogui.PAUSE=0.2
def read(path,default):
    if not path.exists(): return default
    try: return json.loads(path.read_text(encoding="utf-8"))
    except (OSError,json.JSONDecodeError): return default
def paste(value): pyperclip.copy(str(value)); pyautogui.hotkey("ctrl","v"); time.sleep(.2)
def select_internship():
    # Portal-specific keyboard sequence; adjust if your portal dropdown differs.
    pyautogui.press("tab"); time.sleep(.3); pyautogui.write("a",interval=.2); time.sleep(.5); pyautogui.press("enter"); pyautogui.press("tab",presses=2,interval=.2)
def select_date(date_text,cal):
    target=date.fromisoformat(date_text); ref=date.fromisoformat(cal["reference_date"]); rx,ry=cal["reference_day_position"]; cw=cal["cell_width"]; ch=cal["cell_height"]
    def index(d):
        first=calendar.monthrange(d.year,d.month)[0]; offset=(first+1)%7; n=offset+d.day-1; return n//7,n%7
    tr,tc=index(target); rr,rc=index(ref); x=cal.get("saturday_x",rx+(tc-rc)*cw) if tc==6 else rx+(tc-rc)*cw; y=ry+(tr-rr)*ch
    pyautogui.click(*cal["icon"]); time.sleep(.5); pyautogui.click(*cal["month_dropdown"]); time.sleep(.3); pyautogui.write(target.strftime("%b"),interval=.15); pyautogui.press("enter"); time.sleep(.5); pyautogui.click(x,y); time.sleep(.4); pyautogui.click(*cal["continue_button"]); time.sleep(3)
def fill(report,cfg):
    form=cfg["automation"]["form"]; pyautogui.click(*form["first_field"]); time.sleep(.3)
    values=[report.get("work_summary",""),report.get("hours_worked",""),report.get("reference_links",""),report.get("learnings",""),report.get("blockers","")]
    for i,v in enumerate(values): paste(v); pyautogui.press("tab") if i<len(values)-1 else None
    pyautogui.moveTo(form.get("scroll_x",1500),form.get("scroll_y",600)); pyautogui.scroll(-4); time.sleep(.5); pyautogui.press("tab"); paste(cfg["portal"].get("skill_category","")); time.sleep(.8); pyautogui.click(*form["skill_result"]); time.sleep(.5)
    print("Form is populated. Review all fields in the browser before saving.")
    input("Press Enter to click the configured Save button, or Ctrl+C to cancel...")
    pyautogui.click(*form["save_button"]); time.sleep(1)
    print("Save button clicked. Verify the entry in the portal; this script cannot confirm success.")
def main():
    cfg=load_config(); reports=read(REPORT_FILE,[]); progress=read(PROGRESS_FILE,{}); existing=set(cfg.get("portal",{}).get("existing_entry_dates",[])); start=cfg["internship"]["start_date"]; end=cfg["internship"]["end_date"]
    pending=sorted([r for r in reports if r.get("status")=="Approved - Ready for submission" and start<=r.get("date","")<=end and r.get("date") not in existing and progress.get(r.get("date")) not in ("Submitted","Verified")],key=lambda r:r.get("date",""))
    if not pending: print("No approved entries waiting for form filling."); return
    print("Queued dates:"); [print(r.get("date"),r.get("topic","")) for r in pending]
    print("Open the portal manually and navigate to the diary date/internship selection page."); input("Press Enter when ready...")
    for i,r in enumerate(pending,1):
        print(f"\nEntry {i}/{len(pending)}: {r['date']}"); print("Confirm this report is accurate and hours are actual.")
        input("Press Enter to continue, Ctrl+C to stop..."); select_internship(); select_date(r["date"],cfg["automation"]["calendar"]); fill(r,cfg)
        print("After confirming the portal saved the entry, update progress.json using menu option 11.")
if __name__=="__main__": main()
