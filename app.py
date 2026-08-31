import os
from flask import Flask, render_template
from config import Config
from extensions import db, login_manager
from models import User, Job, Company


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    db.init_app(app)
    login_manager.init_app(app)

    from routes.auth import auth_bp
    from routes.seeker import seeker_bp
    from routes.employer import employer_bp
    from routes.admin import admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(seeker_bp)
    app.register_blueprint(employer_bp)
    app.register_blueprint(admin_bp)

    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    @app.route('/')
    def index():
        recent_jobs = (
            Job.query.filter_by(is_active=True)
            .order_by(Job.posted_at.desc())
            .limit(6)
            .all()
        )
        return render_template('index.html', jobs=recent_jobs)

    @app.errorhandler(404)
    def not_found(e):
        return render_template('404.html'), 404

    with app.app_context():
        db.create_all()
        _seed_admin()

    return app


def _seed_admin():
    """Create a default admin account on first run, if none exists."""
    if not User.query.filter_by(role='admin').first():
        admin = User(name='Administrator', email='admin@jobportal.com', role='admin')
        admin.set_password('Admin@123')
        db.session.add(admin)
        db.session.commit()
        print(' * Default admin created -> email: admin@jobportal.com | password: Admin@123')


app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
