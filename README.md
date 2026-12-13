# AI Meeting Minutes Generator

Turns a meeting transcript into short, structured notes: summary, decisions,
action items (owner, task, deadline), open questions and next meeting.

## Run

Needs Python 3.8+. No packages to install.

    python app.py

Open http://127.0.0.1:8000, click **Load sample**, then **Generate minutes**.

## AI mode

Get a key from Google AI Studio, then set it before starting the app.

    # Windows PowerShell
    $env:GEMINI_API_KEY="your-key"
    # macOS / Linux
    export GEMINI_API_KEY="your-key"

The default model is `gemini-3.8-flash`. Set `GEMINI_MODEL` to use another.
Never put your key in the code or push it to GitHub.

## Test

    python -m unittest

## Files

| File | Purpose |
|---|---|
| app.py | Local web server |
| minutes.py | Offline regex rules and Gemini call |
| index.html | User interface (HTML, CSS, JavaScript) |
| test_minutes.py | Tests for offline mode |

## Limitations

- Written transcripts only; no audio.
- Offline mode handles simple English phrases such as "We decided" and "I will".
- Offline mode lists every question, even ones answered later.
- Review names and deadlines before sharing.
- Use sample data for practice. Send company transcripts to Gemini only with permission.

## Future improvements

Audio to text, PDF export, email, deadline reminders.
