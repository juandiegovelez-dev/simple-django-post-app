# Plan — Blog AWS (Django + PostgreSQL + Beanstalk)

## Alcance

Blog simple. Público: lista y lectura de posts. Auth: registro, login, logout. Logueado: perfil con sus posts y creación de post en Markdown.

## Casos de uso

1. **Tablón público** — cualquiera ve lista de posts (título, fecha, autor) sin login, filtrable por tipo.
2. **Detalle público** — ver post con contenido Markdown renderizado y saneado.
3. **Registro** — username + password con `UserCreationForm` de Django.
4. **Login / Logout** — sesiones con auth de Django.
5. **Perfil** (`login_required`) — lista solo sus posts + botón "Nuevo post".
6. **Crear post** (`login_required`) — EasyMDE + título/tipo; se guarda con `author = request.user`.
7. **Eliminar post** — solo el autor puede borrar el suyo (POST + confirmación).

## Qué construir

- App `blog`:
  - `models.Post`: `title`, `body` (Markdown), `type` (choices), `author` FK→User, `created_at`. Todo público, sin borradores.
  - `views`: `post_list` (filtro `?type=`), `post_detail`, `profile`, `post_create`, `post_delete`, `health`.
  - `forms.PostForm`.
  - `urls`: `/posts/`, `/posts/<pk>/`, `/posts/<pk>/eliminar/`, `/profile/`, `/profile/nuevo/`.
- Templates: `base.html`, landing, tablón, detalle, perfil, form, auth, errores 404/500. Tailwind CDN.
- Markdown: lib `markdown` + saneo con `bleach`; editor EasyMDE (CDN).
- Auth: `LoginView`, `LogoutView`, `UserCreationForm` + templates propios.
- Settings: `SECRET_KEY`/`DEBUG`/`ALLOWED_HOSTS` desde env; `DATABASE_URL` (psycopg3); `whitenoise` para estáticos; `CSRF_TRUSTED_ORIGINS` desde env.
- Deploy: Python **3.12** (`.python-version` + `requires-python`), `requirements.txt` generado con `uv export`, `.ebextensions/python.config` (migrate + collectstatic), `.ebignore`. Pasos en `deploy.md`.
- Tests: permisos — anónimo no crea post, usuario no borra post ajeno.

## Fases

1. [x] **Base + modelo** — app `blog`, modelo `Post`, migraciones, admin.
2. [x] **Tablón público** — `base.html`, lista de posts, filtros por tipo.
3. [x] **Auth** — registro, login, logout.
4. [x] **Perfil** — posts propios, protegido.
5. [x] **Nuevo post** — form + EasyMDE + redirect a perfil.
6. [x] **Detalle + Markdown** — render saneado + borrado del autor.
7. [x] **Beanstalk** — Python 3.12, `pip install` vía `uv export` (EB no usa uv), `requirements.txt`, `.ebextensions`, `.ebignore`, envs de producción. Pasos en `deploy.md`.
8. [x] **Tests + lint** — permisos (crear/borrar) + ruff.

## Tech

- Django 6.1, PostgreSQL (Neon), psycopg3
- Tailwind CDN v4, EasyMDE CDN
- Ruff + pre-commit
