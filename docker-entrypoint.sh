#!/bin/sh
set -e

DATA_DIR="${DATA_DIR:-/app/data}"
mkdir -p "$DATA_DIR/media"

# Birinchi ishga tushirishda — bazani va media fayllarni seed/ dan ko'chiramiz.
# Volume'da baza allaqachon bo'lsa, tegilmaydi (admin o'zgarishlari saqlanadi).
if [ ! -f "$DATA_DIR/db.sqlite3" ] && [ -f "seed/db.sqlite3" ]; then
    echo "[entrypoint] Seeding database -> $DATA_DIR/db.sqlite3"
    cp seed/db.sqlite3 "$DATA_DIR/db.sqlite3"
fi
if [ -d "seed/media" ]; then
    cp -rn seed/media/. "$DATA_DIR/media/" 2>/dev/null || true
fi

echo "[entrypoint] Running migrations"
python manage.py migrate --noinput

echo "[entrypoint] Collecting static files"
python manage.py collectstatic --noinput --clear

# DJANGO_SUPERUSER_PASSWORD berilgan bo'lsa — admin foydalanuvchini yaratamiz/yangilaymiz
if [ -n "$DJANGO_SUPERUSER_PASSWORD" ]; then
    echo "[entrypoint] Ensuring superuser"
    python manage.py shell <<'PYEOF'
import os
from django.contrib.auth import get_user_model
U = get_user_model()
username = os.environ.get("DJANGO_SUPERUSER_USERNAME", "admin")
email = os.environ.get("DJANGO_SUPERUSER_EMAIL", "admin@example.com")
password = os.environ.get("DJANGO_SUPERUSER_PASSWORD")
obj, _ = U.objects.get_or_create(username=username, defaults={"email": email})
obj.email = obj.email or email
obj.is_staff = True
obj.is_superuser = True
obj.set_password(password)
obj.save()
print(f"  superuser ready: {username}")
PYEOF
fi

PORT="${PORT:-8000}"
echo "[entrypoint] Starting gunicorn on 0.0.0.0:$PORT"
exec gunicorn core.wsgi:application \
    --bind "0.0.0.0:$PORT" \
    --workers "${WEB_CONCURRENCY:-3}" \
    --access-logfile - \
    --error-logfile -
