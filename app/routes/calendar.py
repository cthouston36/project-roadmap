from flask import Blueprint, jsonify, render_template, request

from app.models import Milestone, Owner, Project

calendar_bp = Blueprint("calendar", __name__)


@calendar_bp.route("/")
def index():
    owners = Owner.query.order_by(Owner.name.asc()).all()
    return render_template("calendar/index.html", owners=owners)


@calendar_bp.route("/events")
def events():
    owner_id = request.args.get("owner_id", type=int)
    project_query = Project.query
    milestone_query = Milestone.query.join(Project)
    if owner_id:
        project_query = project_query.filter(Project.owner_id == owner_id)
        milestone_query = milestone_query.filter(Project.owner_id == owner_id)

    items = []
    for project in project_query.all():
        if project.target_date:
            items.append(
                {
                    "title": f"{project.name} target",
                    "date": project.target_date.isoformat(),
                    "type": "project",
                    "state": project.status,
                    "owner": project.owner.name,
                    "url": f"/projects/{project.id}",
                }
            )

    for milestone in milestone_query.all():
        items.append(
            {
                "title": milestone.title,
                "date": milestone.due_date.isoformat(),
                "type": "milestone",
                "state": milestone.state,
                "owner": milestone.project.owner.name,
                "project": milestone.project.name,
                "url": f"/projects/{milestone.project_id}",
            }
        )

    return jsonify(items)

