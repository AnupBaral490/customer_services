#!/bin/bash
set -e

# Run migrations
python config/manage.py migrate

# Collect static files  
python config/manage.py collectstatic --noinput

echo "Build complete!"

