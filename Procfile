web: gunicorn config.wsgi:application --bind 0.0.0.0:$PORT --chdir /opt/render/project/src/config
release: cd /opt/render/project/src/config && python manage.py migrate
