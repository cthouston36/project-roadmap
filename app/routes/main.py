from datetime import date, timedelta

from flask import Blueprint, render_template

from app.models import Milestone, Project

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def dashboard():
    today = date.today()
    soon = today + timedelta(days=7)
    projects = Project.query.order_by(Project.target_date.asc()).all()
    approaching = (
        Milestone.query.filter(Milestone.completed_at.is_(None))
        .filter(Milestone.due_date >= today)
        .filter(Milestone.due_date <= soon)
        .order_by(Milestone.due_date.asc())
        .all()
    )
    overdue = (
        Milestone.query.filter(Milestone.completed_at.is_(None))
        .filter(Milestone.due_date < today)
        .order_by(Milestone.due_date.asc())
        .all()
    )
    return render_template(
        "dashboard.html",
        projects=projects,
        approaching=approaching,
        overdue=overdue,
    )

