from .app import create_app

# Create the Flask application instance for WSGI servers / `flask run`.
app = create_app()

__all__ = ['app', 'create_app']
