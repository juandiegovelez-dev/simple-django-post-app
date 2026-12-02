# Plan — Blog AWS (Django + PostgreSQL + Beanstalk)

## Alcance
Blog simple. Público: lista y lectura de posts. Auth: registro, login, logout. Logueado: perfil con sus posts y creación de post en Markdown.

## Casos de uso
1. **Tablón público** — cualquiera ve lista de posts (título, fecha, autor) sin login.
2. **Detalle público** — ver post con contenido Markdown renderizado (seguro, HTML saneado).
3. **Registro** — username + password (UserCreationForm de Django).
4. **Login / Logout** — sesiones con auth de Django.
5. **Perfil** (`login_required`) — lista solo sus posts + botón "Nuevo post".
6. **Crear post** (`login_required`) — formulario título + Markdown; se guarda con autor = request.user.

Fuera de alcance (a menos que lo pidas): editar/borrar posts, borradores/comentarios, categorías, API REST, CSRF-free endpoints.

## Qué construir
- App `blog`:
  - `models.Post`: `title`, `slug` (auto desde título + fecha), `body` (Markdown), `author` FK→User, `created_at`. Sin flag de publicado: todo es público.
  - `views`: `post_list`, `post_detail`, `profile`, `post_create` (LoginRequiredMixin / @login_required).
  - `forms.PostForm` (campos title, body).
  - `urls`: `/`, `/post/<slug>/`, `/accounts/login|logout|register/`, `/profile/`, `/profile/nuevo/`.
- Templates: `base.html` +5 páginas, CSS mínimo en `static/`.
- Markdown: lib `markdown` + saneo con `bleach` (nunca `|safe` sin limpiar).
- Auth: vistas genéricas de Django (`LoginView`, `LogoutView`, `UserCreationForm`) + templates propios.
- Settings: `SECRET_KEY`/`DEBUG`/`ALLOWED_HOSTS` desde env; `DATABASE_URL` ya existe; `whitenoise` para estáticos; arreglar `MAILERS` (no es setting Django).
- Beanstalk: `.ebextensions/python.config` (Python version), hook de `manage.py migrate` + `collectstatic` en deploy, README con pasos (`eb init/create/deploy`).
- Tests: 1 archivo — crear post requiere login, listado público, registro+login.

## Fases

1. [x] **Base + modelo** — app `blog`, modelo `Post`, migraciones, admin registrado. (Postgres ya configurado)
2. [ ] **Tablón público** — `base.html`, template lista, `post_list` en `/`.
3. [ ] **Auth** — registro, login, logout: urls, settings `LOGIN_REDIRECT_URL`, templates.
4. [ ] **Perfil** — `profile` con lista de posts del usuario (protegido).
5. [ ] **Nuevo post** — form + vista `post_create` + redirect a perfil.
6. [ ] **Detalle + Markdown** — `post_detail` renderizando `body` con markdown+bleach.
7. [ ] **Beanstalk** — settings por env, whitenoise, `.ebextensions`, hooks migrate/collectstatic, README deploy.
8. [ ] **Tests + lint** — tests mín

## tech
- Tailwind CDN
- PosgressSql
