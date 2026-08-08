# MTG Experience — Django site

Server-rendered rewrite of the MTG Experience talent management site: Django templates, plain
HTML, external CSS/JS, inline SVG icons, and no frontend build step.

- **Backend:** Django 5.2, SQLite by default, WhiteNoise for static files
- **Frontend:** semantic HTML templates, one external stylesheet, one external script
- **Icons/artwork:** SVG only (`static/img/`, plus an inline sprite in `templates/partials/icons.html`)
- **SEO:** per-page titles/descriptions, canonical URLs, Open Graph and Twitter cards, JSON-LD
  (`Organization`, `WebSite`, `AboutPage`, `CollectionPage` with a `Person` list, `ContactPage`,
  breadcrumbs), `sitemap.xml` and `robots.txt`
- **Animations:** IntersectionObserver scroll reveals, animated stat counters, hover transitions,
  all disabled under `prefers-reduced-motion`

## Getting started

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
cp .env.example .env
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

The site is then at http://127.0.0.1:8000/.

## Routes

| Path                   | Description                                    |
| ---------------------- | ---------------------------------------------- |
| `/`                    | Home: hero, stats, services, featured creators |
| `/about/`              | Company story, timeline, working principles    |
| `/creators/`           | Full roster                                    |
| `/contact/`            | Contact details and inquiry form               |
| `/contact/thank-you/`  | Post-submission confirmation                   |
| `/sitemap.xml`         | Generated sitemap                              |
| `/robots.txt`          | Generated robots file                          |
| `/admin/`              | Inquiry management                             |

## Content

All copy, roster data, stats and imagery live in `pages/site_data.py`. Editing that module updates
every page and the structured data with it.

## Contact form

Submissions are validated server side, stored as `pages.Inquiry` rows (readable in the admin), and
followed by a redirect to the thank-you page so refreshing cannot resubmit. A hidden honeypot field
drops obvious bot traffic.

## Checks

```bash
.venv/bin/python manage.py test          # 29 tests: pages, forms, SEO output
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/python manage.py check --deploy
.venv/bin/python manage.py collectstatic --noinput
```

## Production notes

Set `DJANGO_DEBUG=False`, a real `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, `DATABASE_URL`, and
`SITE_DOMAIN` (used for canonical URLs, Open Graph images and JSON-LD). Railway uses
`railway.toml` to collect static files, run migrations, ensure the environment-configured
superadmin exists, and serve the site with Gunicorn. Set
`DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, and `DJANGO_SUPERUSER_PASSWORD` as private
Railway variables before the first deploy. With `DEBUG=False`, static files are served by
WhiteNoise from hashed, compressed filenames.
