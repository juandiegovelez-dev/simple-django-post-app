# Deploy — AWS Elastic Beanstalk (Python 3.12 + pip)

## Ya configurado en el repo

- `whitenoise` en `MIDDLEWARE` + `STATIC_ROOT`/`STORAGES` (sirve estáticos sin S3).
- `SECURE_PROXY_SSL_HEADER` y `CSRF_TRUSTED_ORIGINS` desde env.
- `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` desde env.
- `.ebextensions/python.config` — WSGIPath + `migrate` y `collectstatic` automáticos en cada deploy.
- `.ebignore` — excluye `.venv`, `.env`, `__pycache__`, `.ruff_cache`, `staticfiles`.
- `requirements.txt` — generado con `uv export`.

Regenerar `requirements.txt` al cambiar dependencias (sin dev deps):

```bash
uv export --format requirements-txt --no-hashes --no-dev -o requirements.txt
```

## 1. Instalar CLIs

```bash
uv tool install awsebcli
uv tool install awscli
aws configure   # región sa-east-1, credenciales IAM
```

## 2. Crear entorno

```bash
eb init -p python todo-blog --region sa-east-1
eb create todo-blog-env
```

## 3. Variables de entorno (prod)

```bash
eb setenv \
  DEBUG=False \
  SECRET_KEY="<generar: uv run python -c \"from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())\">" \
  ALLOWED_HOSTS="todo-blog-env.eba-xxxxx.sa-east-1.elasticbeanstalk.com" \
  CSRF_TRUSTED_ORIGINS="https://todo-blog-env.eba-xxxxx.sa-east-1.elasticbeanstalk.com" \
  DATABASE_URL="postgresql://usuario:password@ep-xxxx-pooler.sa-east-1.aws.neon.tech/neondb?sslmode=require"
```

El dominio se conoce recién después de `eb create`. Neon exige `?sslmode=require`.

## 4. Deploy y verificación

```bash
eb deploy
eb logs
curl https://<dominio-eb>/health/
```

## 5. Superusuario

```bash
eb ssh
source /var/app/venv/*/bin/activate
cd /var/app/current
python manage.py createsuperuser
```

## Endurecer HTTPS (opcional)

Solo si configuras certificado ACM y el sitio queda 100% en HTTPS. Añadir en `settings.py`:

```python
if not DEBUG:
    SECURE_SSL_REDIRECT = True
    SESSION_COOKIE_SECURE = True
    CSRF_COOKIE_SECURE = True
```

No activar antes del certificado: el dominio por defecto de Beanstalk es HTTP y rompería login.

## Django Key
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```
