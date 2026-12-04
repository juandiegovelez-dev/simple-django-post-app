# TODO Blog

Blog minimalista en Django + PostgreSQL, desplegable en AWS Elastic Beanstalk.

- **Público:** landing, tablón de entradas con filtro por categoría y detalle con Markdown renderizado y saneado (bleach).
- **Cuenta:** registro, login/logout con auth de Django.
- **Perfil:** lista de tus entradas, crear entrada con editor Markdown (EasyMDE) y borrar solo las propias.
- **Ops:** endpoint `/health/`, whitenoise para estáticos, migraciones automáticas en deploy.

## Arquitectura

![Arquitectura](docs/arq.jpg)

Stack: Django 6 · PostgreSQL (Neon) · Tailwind CDN · EasyMDE · whitenoise · AWS Elastic Beanstalk.

## Setup

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Crear `.env` con:

```
SECRET_KEY=<clave>
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=postgresql://usuario:password@host:5432/dbname
```

Opcional en producción: `CSRF_TRUSTED_ORIGINS=https://tu-dominio`.

## Pruebas

```bash
uv run python manage.py test blog --keepdb
```

`--keepdb` evita el teardown que falla con el pooler de Neon.

## Lint

```bash
uv run ruff check blog config
uv run ruff format --check blog config
uv add --dev pre-commit
uv run pre-commit install
```

## Deploy

Instrucciones completas en [docs/deploy.md](docs/deploy.md).
