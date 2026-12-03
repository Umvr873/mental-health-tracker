# Mental Health Tracker

A Django web app for daily wellbeing check-ins. Users log their mood, stress and sleep each day, then see their trends over time on a dashboard.

## Features

- **Accounts:** register, log in and log out
- **Daily check-ins:** mood (1–10), stress (1–10), sleep hours and sleep quality
- **History:** view, edit and delete past entries
- **Dashboard:** Chart.js trend charts plus a plain-text summary of recent patterns
- **Admin panel** through Django admin

## Tech stack

Python · Django · SQLite · Chart.js · HTML/CSS

## Run it locally

```bash
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage2.py migrate
python manage2.py runserver
```

Open http://127.0.0.1:8000

Optional admin account:

```bash
python manage2.py createsuperuser
```

Then open http://127.0.0.1:8000/admin/

## Configuration

For local use nothing needs setting. Before deploying, set these environment variables:

| Variable | Purpose |
|---|---|
| `DJANGO_SECRET_KEY` | A long random secret key |
| `DJANGO_DEBUG` | Set to `0` in production |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated domain names, for example `myapp.onrender.com` |

## Project structure

```
mental-health-tracker/
├── config/       # Django settings and URLs
├── tracker/      # app: models, forms, views, URLs
├── templates/    # HTML pages
└── manage2.py    # Django management script
```

---

**Author:** Umar Sani Mohammed · [LinkedIn](https://www.linkedin.com/in/umar-mohammed-sani-032497311) · [GitHub](https://github.com/Umvr873)
