# Production Deployment Requirements

## System Requirements
- Python 3.8+
- Django 4.0+
- SQLite (included with Python)

## Quick Deployment

### Development Server
```bash
# Run the existing batch file
run.bat

# Or run manually
python manage.py runserver
```

### Production Deployment
```bash
# Run the production deployment script
python deploy.py
```

## Manual Production Steps

1. **Environment Setup**
   ```bash
   pip install django gunicorn
   ```

2. **Configuration Checks**
   ```bash
   python manage.py check --deploy
   ```

3. **Database Migration**
   ```bash
   python manage.py migrate
   ```

4. **Static Files Collection**
   ```bash
   python manage.py collectstatic --noinput
   ```

5. **Start Production Server**
   ```bash
   # Using Gunicorn (recommended for production)
   gunicorn GraphPassword.wsgi:application --bind 0.0.0.0:8000
   
   # Or using Django's built-in server (for testing)
   python manage.py runserver 0.0.0.0:8000
   ```

## Production Configuration

For production deployment, update these settings in `GraphPassword/settings.py`:

1. **Security Settings**
   ```python
   DEBUG = False
   ALLOWED_HOSTS = ['your-domain.com', 'www.your-domain.com']
   SECRET_KEY = 'your-secure-secret-key-here'
   ```

2. **Database** (Optional - switch to PostgreSQL/MySQL for production)
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'graphpassword_db',
           'USER': 'db_user',
           'PASSWORD': 'db_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

3. **Static Files** (for production web servers)
   ```python
   STATIC_URL = '/static/'
   STATIC_ROOT = '/var/www/graphpassword/static/'
   ```

## Web Server Configuration

### Nginx Configuration Example
```nginx
server {
    listen 80;
    server_name your-domain.com;
    
    location /static/ {
        alias /var/www/graphpassword/static/;
        expires 30d;
    }
    
    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Deployment Checklist

- [ ] Set DEBUG = False
- [ ] Configure ALLOWED_HOSTS
- [ ] Set secure SECRET_KEY
- [ ] Run database migrations
- [ ] Collect static files
- [ ] Set up web server (Nginx/Apache)
- [ ] Configure HTTPS/SSL
- [ ] Set up process monitoring (systemd/supervisor)
- [ ] Configure backups
- [ ] Set up logging

## Access Information

- **Development URL**: http://127.0.0.1:8000
- **Application**: Graphical Password Authentication System
- **Admin Panel**: http://127.0.0.1:8000/admin/

## Troubleshooting

1. **Static files not loading**: Run `python manage.py collectstatic --noinput`
2. **Database errors**: Run `python manage.py migrate`
3. **Permission denied**: Check file permissions and user access
4. **Port already in use**: Change port or kill existing process

## Support

For issues with the graphical password authentication system, check:
- Django logs at `logs/django.log` (if configured)
- Web server logs (Nginx/Apache)
- Application error messages
