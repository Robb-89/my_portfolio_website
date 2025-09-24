from flask import Flask
from flask_wtf import CSRFProtect

csrf = CSRFProtect()

def create_app():
    app = Flask(__name__)

    # use a strong secret key (replace with env var in production)
    app.config['SECRET_KEY'] = "your-secret-key"

    # 🔒 Cookie hardening
    app.config.update(
        SESSION_COOKIE_SECURE=True,      # Only send cookies over HTTPS
        SESSION_COOKIE_HTTPONLY=True,    # Prevent JS access to cookies
        SESSION_COOKIE_SAMESITE="Lax"    # Lax = safe for most apps; use "Strict" if you don’t need cross-site POSTs at all
    ) 




# enable CSRF protection
    csrf.init_app(app)

    from app import routes
    app.register_blueprint(routes.bp)
    # Add security headers
    @app.after_request
    def set_security_headers(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "script-src 'self'; "
            "style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data:; "
            "font-src 'self'; "
            "object-src 'none'; "
            "frame-ancestors 'none'; "
            "base-uri 'self'; "
        )
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"
        return response


    return app
