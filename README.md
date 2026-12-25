# Nova Study Reminder

A free starter prototype for turning pasted study timetables into a structured reminder list.

## Current version
This is **Phase 1: a local web prototype**. It parses common timetable lines and displays reminders in the browser. It does not yet send SMS or create Android system notifications.

## Requirements
- Python 3.10+
- Flask

## Run on Windows
1. Extract the ZIP.
2. Open the `Nova_Study_Reminder` folder.
3. Click the address bar in File Explorer, type `cmd`, and press Enter.
4. Run:
   ```bat
   py -m pip install -r requirements.txt
   py app.py
   ```
5. Open http://127.0.0.1:5000 in your browser.

## Example timetable
```text
Monday
6:00 AM - Mathematics
7:30 PM - Science
Tuesday
5:00 PM - English
```

## Next development stages
1. Improve timetable parsing (dates, recurring days, AM/PM, ranges).
2. Add saved schedules and editing.
3. Package the interface as an Android app.
4. Add Android notifications.
5. Investigate SIM-based SMS sending with explicit user permission and Google Play policy compliance.

## Important
- Keep this prototype private while it is being developed.
- Do not paste sensitive personal information.
- SMS is not guaranteed to be free: mobile operators may charge according to the user's plan.
