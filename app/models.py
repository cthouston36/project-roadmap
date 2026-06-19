from datetime import date, datetime

from .extensions import db


class Owner(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    email = db.Column(db.String(255), nullable=True)

    projects = db.relationship("Project", back_populates="owner")

    def __repr__(self):
        return f"<Owner {self.name}>"


class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.String(40), nullable=False, default="active")
    start_date = db.Column(db.Date, nullable=False, default=date.today)
    target_date = db.Column(db.Date, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    owner_id = db.Column(db.Integer, db.ForeignKey("owner.id"), nullable=False)
    owner = db.relationship("Owner", back_populates="projects")

    milestones = db.relationship(
        "Milestone",
        back_populates="project",
        cascade="all, delete-orphan",
        order_by="Milestone.due_date.asc(), Milestone.sort_order.asc()",
    )
    deliverables = db.relationship(
        "Deliverable",
        back_populates="project",
        cascade="all, delete-orphan",
    )

    @property
    def completion_percent(self):
        if not self.milestones:
            return 0
        complete = sum(1 for milestone in self.milestones if milestone.completed_at)
        return round((complete / len(self.milestones)) * 100)


class Milestone(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(180), nullable=False)
    due_date = db.Column(db.Date, nullable=False)
    completed_at = db.Column(db.DateTime, nullable=True)
    sort_order = db.Column(db.Integer, nullable=False, default=0)
    notes = db.Column(db.Text, nullable=True)

    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)
    project = db.relationship("Project", back_populates="milestones")

    @property
    def state(self):
        today = date.today()
        if self.completed_at:
            return "complete"
        if self.due_date < today:
            return "overdue"
        if (self.due_date - today).days <= 7:
            return "approaching"
        return "upcoming"


class Deliverable(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(180), nullable=False)
    details = db.Column(db.Text, nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)

    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)
    project = db.relationship("Project", back_populates="deliverables")

