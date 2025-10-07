from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Vulnerability(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=True)
    severity = db.Column(db.String(50), nullable=False)  # e.g., Critical, High, Medium, Low
    host = db.Column(db.String(255), nullable=False)
    port = db.Column(db.Integer, nullable=True)
    status = db.Column(db.String(50), default='Discovered') # e.g., Discovered, In Progress, Resolved
    discovery_date = db.Column(db.DateTime, default=datetime.utcnow)
    mitigation_notes = db.Column(db.Text, nullable=True)
    cve_id = db.Column(db.String(255), nullable=True)

    def __repr__(self):
        return f'<Vulnerability {self.name} on {self.host}>'

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'severity': self.severity,
            'host': self.host,
            'port': self.port,
            'status': self.status,
            'discovery_date': self.discovery_date.isoformat() if self.discovery_date else None,
            'mitigation_notes': self.mitigation_notes,
            'cve_id': self.cve_id
        }

