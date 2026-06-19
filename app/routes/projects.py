from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.extensions import db
from app.models import Deliverable, Milestone, Owner, Project

projects_bp = Blueprint("projects", __name__)


def parse_date(value):
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d").date()


@projects_bp.route("/")
def index():
    owner_id = request.args.get("owner_id", type=int)
    owners = Owner.query.order_by(Owner.name.asc()).all()
    query = Project.query
    if owner_id:
        query = query.filter(Project.owner_id == owner_id)
    projects = query.order_by(Project.target_date.asc()).all()
    return render_template(
        "projects/index.html",
        projects=projects,
        owners=owners,
        selected_owner_id=owner_id,
    )


@projects_bp.route("/new", methods=["GET", "POST"])
def create():
    owners = Owner.query.order_by(Owner.name.asc()).all()
    if request.method == "POST":
        owner_name = request.form.get("owner_name", "").strip()
        owner = None
        if request.form.get("owner_id"):
            owner = Owner.query.get(int(request.form["owner_id"]))
        if not owner and owner_name:
            owner = Owner(name=owner_name)
            db.session.add(owner)
        if not owner:
            flash("Select an owner or add a new owner.", "error")
            return render_template("projects/new.html", owners=owners)

        project = Project(
            name=request.form["name"].strip(),
            description=request.form.get("description", "").strip(),
            owner=owner,
            start_date=parse_date(request.form.get("start_date")),
            target_date=parse_date(request.form.get("target_date")),
            status=request.form.get("status", "active"),
        )
        db.session.add(project)
        db.session.commit()
        flash("Project created.", "success")
        return redirect(url_for("projects.detail", project_id=project.id))

    return render_template("projects/new.html", owners=owners)


@projects_bp.route("/<int:project_id>")
def detail(project_id):
    project = Project.query.get_or_404(project_id)
    return render_template("projects/detail.html", project=project)


@projects_bp.route("/<int:project_id>/milestones", methods=["POST"])
def add_milestone(project_id):
    project = Project.query.get_or_404(project_id)
    milestone = Milestone(
        project=project,
        title=request.form["title"].strip(),
        due_date=parse_date(request.form["due_date"]),
        notes=request.form.get("notes", "").strip(),
    )
    db.session.add(milestone)
    db.session.commit()
    flash("Milestone added.", "success")
    return redirect(url_for("projects.detail", project_id=project.id))


@projects_bp.route("/milestones/<int:milestone_id>/complete", methods=["POST"])
def complete_milestone(milestone_id):
    milestone = Milestone.query.get_or_404(milestone_id)
    milestone.completed_at = datetime.utcnow()
    db.session.commit()
    flash("Milestone marked complete.", "success")
    return redirect(url_for("projects.detail", project_id=milestone.project_id))


@projects_bp.route("/<int:project_id>/deliverables", methods=["POST"])
def add_deliverable(project_id):
    project = Project.query.get_or_404(project_id)
    deliverable = Deliverable(
        project=project,
        name=request.form["name"].strip(),
        details=request.form.get("details", "").strip(),
    )
    db.session.add(deliverable)
    db.session.commit()
    flash("Deliverable added.", "success")
    return redirect(url_for("projects.detail", project_id=project.id))

