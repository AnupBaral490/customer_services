web: cd config && gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
release: cd config && python manage.py migrate && python manage.py reset_admin
