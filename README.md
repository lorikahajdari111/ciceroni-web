# Ciceroni Web

A Django web application for discovering cultural landmarks, with a public website, admin dashboard, blog/news section, FAQ system, contact messages, and a REST API.

Built by **Lorika Hajdari** as a university diploma project.

**Live demo:** [https://ciceroni-web.onrender.com](https://ciceroni-web.onrender.com)

## Features

- Landmark browsing, detail pages, and search
- Blog/news posts with comments
- FAQ system with published answers
- Contact messages
- Custom admin dashboard for staff
- Django admin for content management
- REST API with token/session authentication
- Multi-language support setup

## Tech Stack

- Python
- Django 4.2
- SQLite
- Django REST Framework
- django-cors-headers
- Pillow
- HTML, CSS, JavaScript

## Architecture

- `ciceroni/` — Django project settings, URLs, WSGI/ASGI entrypoints
- `guide/` — main app: models, views, staff dashboard, REST API, migrations, fixtures
- `templates/` — public site and staff dashboard templates
- `static/` — theme assets (CSS, JS, fonts)
- `media/` — curated demo photos/video used by the site
- `docs/screenshots/` — images used in this README

## Screenshots

The screenshots below show the public website, landmark pages, blog/news, FAQ, contact, gallery, and admin dashboard.

![Screenshot 01](docs/screenshots/screenshot-01.png)
![Screenshot 02](docs/screenshots/screenshot-02.png)
![Screenshot 03](docs/screenshots/screenshot-03.png)
![Screenshot 04](docs/screenshots/screenshot-04.png)
![Screenshot 05](docs/screenshots/screenshot-05.png)
![Screenshot 06](docs/screenshots/screenshot-06.png)
![Screenshot 07](docs/screenshots/screenshot-07.png)
![Screenshot 08](docs/screenshots/screenshot-08.png)
![Screenshot 09](docs/screenshots/screenshot-09.png)
![Screenshot 10](docs/screenshots/screenshot-10.png)
![Screenshot 11](docs/screenshots/screenshot-11.png)

## Project Structure

```text
ciceroni/        Django project settings and URLs
guide/           Main app: models, views, dashboard, API, migrations
guide/fixtures/  Sample public content (landmarks, gallery images, blog posts, FAQs)
templates/       HTML templates for public site and dashboard
static/          CSS, JS, fonts, and theme assets
media/           Curated landmark/blog photos used by the demo content
docs/screenshots Screenshots used in this README
```

## Getting Started

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run migrations and load the included sample content:

```bash
python manage.py migrate
python manage.py loaddata public_content
```

Create an admin account:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

Open:

```text
http://127.0.0.1:8000/
```

Admin areas:

```text
http://127.0.0.1:8000/admin/
http://127.0.0.1:8000/dashboard/login/
```

Curated landmark/blog photos used by the demo content, plus the Gjilan photo and video used on the About page, are included under `media/`. Other uploads such as scans or user submissions are not committed.

## API

Base path: `/api/`

| Endpoint | Access |
| --- | --- |
| `/api/landmarks/` | Public read, staff write |
| `/api/place-images/` | Public read, staff write |
| `/api/blog-posts/` | Public read, staff write |
| `/api/comments/` | Public read, staff write |
| `/api/contact-messages/` | Staff-managed |
| `/api/auth/login/` | Staff login, returns token |
| `/api/auth/logout/` | Authenticated logout |

Main models: `Landmark`, `PlaceImage`, `Keyword`, `ScanHistory`, `BlogPost`, `Comment`, `ContactMessage`, `FAQ`.

## Deployment

A Render blueprint is included in `render.yaml`.

1. Push this repository to GitHub.
2. In Render, create a new **Web Service** from the repo.
3. Set environment variables: `SECRET_KEY`, `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, and `CORS_ALLOWED_ORIGINS` if needed. Optionally set `ADMIN_USERNAME` and `ADMIN_PASSWORD` to auto-create an admin account on deploy.
4. Deploy — Render runs migrations, loads the sample content fixture, collects static files, and starts `gunicorn ciceroni.wsgi`.

Note: SQLite is fine for a demo, but for production consider PostgreSQL and persistent storage.

## Security

- No real user data, uploaded media, or secrets are committed.
- The included fixture contains public landmark/blog/FAQ content only — no user accounts, contact messages, or personal contact details.
- `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, and `CORS_ALLOWED_ORIGINS` are configurable through environment variables.
- See `.env.example` for the available settings.

## Author & License

Built by Lorika Hajdari as a diploma project.

© 2026 Lorika Hajdari. All rights reserved. See `LICENSE`.
