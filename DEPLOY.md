# Coolify'ga deploy qilish

Django portfolio sayti. Statik fayllar WhiteNoise orqali, ma'lumotlar bazasi —
SQLite (`/app/data` volume'ida saqlanadi). Birinchi deploy'da baza va rasmlar
`seed/` papkasidan avtomatik to'ldiriladi.

## 1. Coolify'da yangi resurs

1. **+ New** → **Application**
2. **Source**: *Public Repository* → `https://github.com/Murodbekkk/portfoliyo1`
3. **Branch**: `main`
4. **Build Pack**: **Dockerfile** (avtomatik aniqlanadi, `Dockerfile` repo ildizida)
5. **Port**: `8000` (Dockerfile'da `EXPOSE 8000`)

## 2. Persistent Storage (MUHIM — bo'lmasa har deploy'da ma'lumot yo'qoladi)

**Storages** bo'limida yangi volume:

| Nom | Mount Path |
|---|---|
| `portfolio-data` | `/app/data` |

Bu yerda `db.sqlite3` va yuklangan rasmlar (`/app/data/media`) saqlanadi.

## 3. Environment Variables

**Environment Variables** bo'limiga:

| Kalit | Qiymat |
|---|---|
| `DJANGO_SECRET_KEY` | uzun tasodifiy satr (pastda) |
| `DJANGO_DEBUG` | `False` |
| `DJANGO_ALLOWED_HOSTS` | `murodbek.cloud.devops-itcenter.uz` (Coolify bergan domen) |
| `DJANGO_CSRF_TRUSTED_ORIGINS` | `https://murodbek.cloud.devops-itcenter.uz` |
| `DJANGO_SUPERUSER_USERNAME` | `murodbek` |
| `DJANGO_SUPERUSER_EMAIL` | `admin@...` |
| `DJANGO_SUPERUSER_PASSWORD` | kuchli parol (admin panelga kirish uchun) |

SECRET_KEY yaratish:
```
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

`DJANGO_ALLOWED_HOSTS` ni ko'rsatmasangiz `*` bo'ladi (Coolify proksisi
orqasida ishlaydi), lekin admin login uchun `DJANGO_CSRF_TRUSTED_ORIGINS`
ni aniq domen bilan berish tavsiya etiladi.

## 4. Deploy

**Deploy** tugmasi. Birinchi build ~2-3 daqiqa.

Loglarda quyidagilarni ko'rasiz:
```
[entrypoint] Seeding database -> /app/data/db.sqlite3
[entrypoint] Running migrations
[entrypoint] Collecting static files
[entrypoint] Ensuring superuser
[entrypoint] Starting gunicorn on 0.0.0.0:8000
```

## 5. Tekshirish

- Sayt: `https://<domen>/`
- Admin: `https://<domen>/admin/` — yuqoridagi superuser bilan kiring
- Admin paneldan barcha matn/rasm/bo'limlarni tahrirlash mumkin

## Keyingi yangilanishlar

`main` branch'ga push qilsangiz Coolify avtomatik qayta deploy qiladi
(webhook yoqilgan bo'lsa) yoki **Redeploy** tugmasini bosing.
Volume saqlanib qolgani uchun admin paneldagi o'zgarishlar yo'qolmaydi.

## PostgreSQL (ixtiyoriy)

SQLite yetarli. PostgreSQL kerak bo'lsa: Coolify'da Postgres resursi
yarating va `DB_ENGINE`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`,
`DB_PORT` env larini qo'shing. Keyin `python manage.py loaddata
fixtures/initial_data.json && python manage.py seed_demo` ni bir marta
ishga tushiring (Coolify terminalidan).
