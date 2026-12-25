from datetime import datetime
from flask import Flask, render_template, request

app = Flask(__name__)

DAYS = {
    "monday", "tuesday", "wednesday", "thursday",
    "friday", "saturday", "sunday"
}

def parse_timetable(raw_text):
    """Parse simple lines such as '6:00 AM - Mathematics'."""
    reminders = []
    current_day = ""

    for original in raw_text.splitlines():
        line = original.strip()
        if not line:
            continue

        if line.lower().rstrip(":") in DAYS:
            current_day = line.rstrip(":").title()
            continue

        # Accept either "6:00 AM - Maths" or "Maths - 6:00 AM".
        parts = line.split(" - ", 1)
        if len(parts) != 2:
            continue

        left, right = (part.strip() for part in parts)
        time_text, subject = (left, right)

        # If the first part doesn't look like a time, try the second part.
        try:
            datetime.strptime(time_text.upper(), "%I:%M %p")
        except ValueError:
            try:
                datetime.strptime(right.upper(), "%I:%M %p")
                time_text, subject = right, left
            except ValueError:
                continue

        reminders.append({
            "day": current_day or "Day not specified",
            "time": time_text.upper(),
            "subject": subject
        })

    return reminders


@app.route("/", methods=["GET", "POST"])
def index():
    timetable = ""
    reminders = []
    error = ""

    if request.method == "POST":
        timetable = request.form.get("timetable", "")
        reminders = parse_timetable(timetable)
        if not reminders:
            error = "I couldn't find any timetable entries. Try the example format shown below."

    return render_template(
        "index.html",
        timetable=timetable,
        reminders=reminders,
        error=error
    )


if __name__ == "__main__":
    # 127.0.0.1 keeps this starter private to the laptop.
    app.run(host="127.0.0.1", port=5000, debug=False)
