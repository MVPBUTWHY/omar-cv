# Omar Sayed — Personal CV Website
#### Video Demo: <https://youtu.be/-inNdK-fASc>
#### Description:

This is my CS50 final project: a personal CV / portfolio website built with
**Flask** (Python) and **SQLite**, styled with hand-written HTML/CSS/JS (no
front-end frameworks, no page builders). The site presents who I am, the
certificates I've earned so far, the skills I'm building, and a working
contact form that lets visitors send me a message directly.

I'm 15 years old and still in the early stages of learning to code, so
instead of pretending to have shipped projects I don't have yet, I designed
the site around what's actually true about me right now: I'm a student who
has completed several real, verifiable online courses (Huawei ICT Academy
and HP LIFE) and who is actively building skills in data analysis, cloud
computing basics, and business fundamentals. The whole visual identity —
graph-paper background, a "record card" hero, and a spreadsheet-style
"Learning Log" table — is built around that idea: a young data enthusiast's
notebook/ledger.

## Why Flask + a database (and not just static HTML)

A plain HTML page would have been enough to *list* my information, but it
wouldn't have let visitors actually reach me without exposing personal
contact details (like a phone number) publicly on the internet, which isn't
something I wanted to do. Instead, the site has a **contact form** that
saves every message into a SQLite database (`cv.db`, created automatically
the first time the app runs), and a small **password-protected inbox** at
`/admin` where I can read the messages I've received. That gave the project
real back-end logic (routes, a database, form validation, sessions) instead
of being a purely static page.

## File structure

```
omar-cv/
├── app.py                     # Flask app: routes, database logic, in-code content
├── cv.db                      # SQLite database (created automatically on first run)
├── requirements.txt           # Python dependencies
├── templates/
│   ├── layout.html            # Shared HTML skeleton (fonts, stylesheet, script)
│   ├── index.html             # The main page: hero, about, learning log, skills, contact
│   ├── admin_login.html       # Password form for the inbox
│   └── admin_inbox.html       # Lists every message submitted through the contact form
└── static/
    ├── css/style.css          # All styling — no CSS framework
    ├── js/script.js           # Scroll-reveal animation (IntersectionObserver)
    ├── images/                # (reserved for a profile photo, if added later)
    └── certificates/          # The real certificate files (image/PDF), linked from the Learning Log
```

### `app.py`

This is where all the logic lives:

- `get_db()` / `init_db()` open a SQLite connection and create the
  `messages` table the first time the app runs.
- `CERTIFICATES`, `SKILLS`, and `SOCIAL_LINKS` hold my actual content. I
  chose to keep this in Python rather than the database because it changes
  rarely and it made the templates simpler to reason about — the database is
  reserved for genuinely dynamic, visitor-generated data (contact messages).
- `index()` renders the homepage and passes it the certificates/skills data.
- `contact()` receives the POST request from the form, validates that none
  of the fields are empty, stores the message with a timestamp, and redirects
  back to the page with a flash message confirming it was sent.
- `admin()` is a very small password gate (a single hard-coded password,
  stored in a constant at the top of the file) that, once unlocked, shows
  every stored message ordered from newest to oldest. `admin_logout()` clears
  the session.

### Templates

`layout.html` is the single shared shell (fonts + one stylesheet + one script)
that every other template extends, so there's only one place to change the
page `<head>`. `index.html` is broken into four sections — About, Learning
Log, Skills, Contact — each wrapped in a `.reveal` class that fades in as the
visitor scrolls, using the `IntersectionObserver` in `script.js`.

### `style.css`

I deliberately avoided the "default AI-generated look" (cream background +
serif + terracotta accent). Instead the whole page uses a **graph-paper /
ledger** identity: a fixed dotted-grid background, a navy ink + muted teal
palette, `Space Grotesk` for headings, `Inter` for body text, and
`JetBrains Mono` for anything that reads like data (IDs, dates, labels) —
because the site is, at its core, about someone learning to work with data.
The certificates table is deliberately built to look like a real ledger/
spreadsheet row, which ties back to my Huawei certificate in
"Information Representation and Data Organization." Every row is also a real
link: clicking it opens the original certificate file (the actual scanned
image or PDF I received from Huawei ICT Academy / HP LIFE, stored in
`static/certificates/`) in a new tab, and the row shows the certificate's
official code/serial number, so anyone can check that the achievement is
genuine instead of just trusting the text on the page.

## Design decisions & things I struggled with

- **Where to keep content.** I went back and forth on whether certificates
  should live in the database. I decided against it because I only update
  this list a few times a year, and hard-coding it in `app.py` kept the
  database focused on one job: storing messages from real visitors.
- **Privacy.** I originally wanted to link my WhatsApp number directly on
  the site, but decided that putting a personal phone number on a public
  website isn't a good idea, especially at my age — the contact form and
  email link solve the same problem more safely.
- **No frameworks.** Everything — layout, animation, form handling — is
  written by hand in plain HTML/CSS/JS and Flask, on purpose, so the project
  actually demonstrates what I learned rather than what a library did for me.

## How to run it locally

```bash
cd omar-cv
pip install -r requirements.txt
python app.py
```

Then open `http://127.0.0.1:5000` in your browser. The database file
`cv.db` is created automatically the first time the app starts.

To view submitted messages, go to `http://127.0.0.1:5000/admin` and enter
the password set in `ADMIN_PASSWORD` at the top of `app.py` (change it
before you ever deploy this publicly).

## Possible future improvements

- Let visitors mark their favorite certificate/skill (would need a second
  table and probably a lightweight way to identify a visitor).
- Add a real profile photo and a downloadable PDF version of the CV.
- Replace the single hard-coded admin password with proper hashed
  credentials if this ever needs to be more secure.
