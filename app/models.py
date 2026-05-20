from app import db
from datetime import datetime

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=True)
    image_path = db.Column(db.String(300), nullable=True)
    risk_score = db.Column(db.Float, default=0.0)
    risk_level = db.Column(db.String(10), default='Low')
    entities_found = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    posted = db.Column(db.Boolean, default=False)

    def __repr__(self):
        return f'<Post {self.id} - {self.risk_level}>'