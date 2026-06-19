from datetime import date, timedelta

from flask import Flask

from config import Config
from .extensions import db


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    db.init_app(app)

    from .routes.calendar import calendar_bp
    from .routes.main import main_bp
    from .routes.projects import projects_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(projects_bp, url_prefix="/projects")
    app.register_blueprint(calendar_bp, url_prefix="/calendar")

    register_cli(app)
    return app


def register_cli(app):
    @app.cli.command("init-db")
    def init_db():
        """Create database tables."""
        with app.app_context():
            db.create_all()
        print("Database initialized.")

    @app.cli.command("seed-db")
    def seed_db():
        """Load starter data for local development."""
        from .models import Deliverable, Milestone, Owner, Project

        with app.app_context():
            if Owner.query.first():
                print("Seed data already exists.")
                return

            owner = Owner(name="Shop Lead", email="shop@example.com")
            project = Project(
                name="Main Street Detour Sign Package",
                description="Fabrication and staging for a roadwork sign order.",
                owner=owner,
                start_date=date.today(),
                target_date=date.today() + timedelta(days=21),
                status="active",
            )
            project.milestones = [
                Milestone(
                    title="Artwork approved",
                    due_date=date.today() + timedelta(days=3),
                    sort_order=1,
                ),
                Milestone(
                    title="Materials cut",
                    due_date=date.today() + timedelta(days=10),
                    sort_order=2,
                ),
                Milestone(
                    title="Ready for pickup",
                    due_date=date.today() + timedelta(days=20),
                    sort_order=3,
                ),
            ]
            project.deliverables = [
                Deliverable(name="24 warning signs"),
                Deliverable(name="12 detour arrows"),
            ]

            db.session.add(project)
            db.session.commit()
        print("Seed data loaded.")

