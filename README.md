# Project Roadmap

A free, Python-based web application for managing shop project roadmaps, owners, milestones, deliverables, timelines, and calendar visibility.

## Local Setup

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
flask init-db
flask seed-db
flask run
```

Open `http://127.0.0.1:5000`.

## Current Structure

- `run.py` - Flask entry point.
- `config.py` - environment-based application configuration.
- `app/__init__.py` - application factory and CLI registration.
- `app/models.py` - core database models.
- `app/routes/` - dashboard, project, and calendar routes.
- `app/templates/` - Jinja templates.
- `app/static/` - CSS and JavaScript assets.

