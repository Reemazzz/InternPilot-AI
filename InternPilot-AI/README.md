# VTU Diary Agent

A configurable Python assistant for planning internship diary entries, preparing drafts, reviewing them, tracking portal status, and assisting with browser form entry. It is a community project, not an official VTU product. Portal interfaces and policies can change.

> **Accuracy and responsibility:** This tool must not invent internship work or hours. Generated entries are placeholders/drafts. Replace them with work you actually completed, enter actual hours, review every field, and submit only if accurate. The user is responsible for portal actions and compliance with their institution's rules.

## Features

- Generate a date tracker from your configured internship period.
- Create a diary plan from your own activity/topic list.
- Prepare editable draft records (not factual reports).
- Review and approve drafts interactively.
- Check duplicate dates and track submission/verification status.
- Assist with portal form filling using configurable screen coordinates.

## Requirements

- Windows recommended for the included clipboard workflow; Python 3.10+ recommended.
- Google Chrome or another browser where you can access your institution's portal.
- A display/browser layout that you calibrate for the coordinate-based helper.

## Installation

```bash
git clone https://github.com/YOUR-USERNAME/VTU-Diary-Agent.git
cd VTU-Diary-Agent
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
copy config.example.json config.json
```

If PowerShell blocks activation, use ` .venv\Scripts\python.exe ` directly or follow Python's venv activation instructions for your shell.

## Configure your project

Edit `config.json` (this file is intentionally git-ignored):

- `internship.role`: your own internship role label.
- `internship.start_date` and `internship.end_date`: inclusive date range, `YYYY-MM-DD`.
- `internship.daily_hours_default`: informational default only; reports must contain actual hours.
- `activities`: topics you may plan to work on. A topic is a prompt, not proof that work occurred.
- `portal.skill_category`: the skill/category text used by your portal.
- `portal.existing_entry_dates`: dates you have confirmed already exist in the portal.
- `automation.calendar` and `automation.form`: screen coordinates and calendar geometry for your display and portal layout.

The application creates local `planned_diaries.json`, `reports.json`, `progress.json`, and `date_tracker.csv` as needed. These are private local data and are excluded from Git.

## Run

```bash
python main.py
```

Use the menu to generate dates and a plan, create drafts, review/approve drafts, inspect pending items, and update submission status. The automatic form helper (menu option 15) only processes drafts marked `Approved - Ready for submission`. It pauses for user confirmation before clicking Save. Verify each saved entry in the portal and update its status yourself.

## Coordinate calibration

Coordinates are screen pixels measured from the top-left of the screen. The sample values in `config.example.json` were measured on one particular setup and are **not universal**. They will usually need adjustment.

1. Set Windows display scaling and browser zoom to the values you intend to use. Keep them unchanged while calibrating and running.
2. Open the portal at the exact page and layout used by the automation. Maximise the browser.
3. Run this temporary helper in a Python terminal (do not commit it):

```python
import time
import pyautogui
print("Move the mouse over the target control...")
time.sleep(5)
print("Coordinates:", pyautogui.position())
print("Screen size:", pyautogui.size())
```

4. Move the pointer to the centre of the calendar icon, month selector, Continue button, first form field, skill result, and Save button. Copy each `(x, y)` pair into the matching `config.json` key.
5. For calendar geometry, use the same month/year view as `reference_date`. Measure the centre of the reference date cell and enter it as `reference_day_position`. Measure horizontal and vertical spacing between adjacent date cells for `cell_width` and `cell_height`. If Saturday cells are offset, adjust `saturday_x`.
6. Test with one non-critical draft and watch every action. Stop immediately with the mouse moved to the top-left corner (PyAutoGUI failsafe) or Ctrl+C.

The keyboard sequence for choosing an internship and the portal's form tab order are also portal-specific. If your portal differs, inspect and adjust `select_internship()` and `fill()` in `15_auto_form_filler.py`. Never try to bypass CAPTCHA, MFA, access controls, or security checks.

## Data and privacy

Never commit login credentials, cookies, browser profiles, screenshots of private portal pages, personal diary text, or actual progress data. `config.json`, `reports.json`, `planned_diaries.json`, `progress.json`, `date_tracker.csv`, `.venv/`, and `local_browser_profile/` are ignored by Git. If secrets were ever committed, removing a file in a later commit is not enough; rotate the exposed secret and clean Git history.