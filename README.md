# Inicializar proyecto y añadir Django
```bash
uv init
uv add django
```

# Crear el proyecto Django
```bash
uv run django-admin startproject myproject .
```

# Ejecutar el servidor de desarrollo
```bash
uv run python manage.py runserver
```

# Pruebas
```bash
uv run python manage.py test blog --keepdb
```

# Config

```bash
# 1. Instalar pre-commit como dev dep
uv add --dev pre-commit

# 2. Instalar hooks
uv run pre-commit install

# 3. (Opcional) instalar hooks de pre-push también
uv run pre-commit install --hook-type pre-push   
```
