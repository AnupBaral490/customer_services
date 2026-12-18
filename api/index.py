import sys
import os
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
sys.path.insert(0, str(project_root / 'config'))

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from django.core.wsgi import get_wsgi_application
from django.http import HttpResponse

# Get the WSGI application
app = get_wsgi_application()

# Vercel serverless handler
def handler(request):
    """
    Vercel serverless handler for Django WSGI application
    """
    # Create a WSGI environment from the request
    environ = {
        'REQUEST_METHOD': request.method,
        'SCRIPT_NAME': '',
        'PATH_INFO': request.path,
        'QUERY_STRING': request.query_string.decode() if request.query_string else '',
        'CONTENT_TYPE': request.META.get('CONTENT_TYPE', ''),
        'CONTENT_LENGTH': request.META.get('CONTENT_LENGTH', ''),
        'SERVER_NAME': request.META.get('SERVER_NAME', 'localhost'),
        'SERVER_PORT': request.META.get('SERVER_PORT', '443'),
        'SERVER_PROTOCOL': 'HTTP/1.1',
        'wsgi.version': (1, 0),
        'wsgi.url_scheme': 'https',
        'wsgi.input': request,
        'wsgi.errors': sys.stderr,
        'wsgi.multithread': True,
        'wsgi.multiprocess': False,
        'wsgi.run_once': False,
    }
    
    # Add headers
    for key, value in request.META.items():
        if key.startswith('HTTP_'):
            environ[key] = value
    
    # Call the WSGI app
    response = app(environ, lambda *args: None)
    
    return response
