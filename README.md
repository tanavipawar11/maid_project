# HomeMaid Finder - Django Project

## Quick Setup

```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate it
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py makemigrations accounts bookings
python manage.py migrate

# 5. Create admin user
python manage.py createsuperuser

# 6. Run server
python manage.py runserver
```

Open http://127.0.0.1:8000 in your browser.

## Features
- **Homeowner**: Search maids, book services, leave reviews
- **Maid**: Dashboard, manage bookings, edit profile
- **Admin**: Full control at /admin/
