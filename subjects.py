from flask_sqlalchemy import SQLAlchemy 
from flask import Flask, request, jsonify

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:SpvcComPo2@122.154.74.198:51046/CP006'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ✅ Model: Subjects
class Subject(db.Model):  # ชื่อ class ควรเป็น Singular และตัวใหญ่ตามมาตรฐาน
    id = db.Column(db.Integer, primary_key=True)
    sj_name = db.Column(db.String(100))
    sj_id = db.Column(db.Integer)

    def to_dict(self):
        return {
            "id": self.id,
            "sj_id": self.sj_id,
            "sj_name": self.sj_name
        }

# ✅ Create tables
with app.app_context():
    db.create_all()

# ✅ CRUD Routes

# Read All Subjects
@app.route('/subjects', methods=['GET'])
def get_subjects():
    subjects = Subject.query.all()
    return jsonify([s.to_dict() for s in subjects])

# Read One Subject by ID
@app.route('/subjects/<int:id>', methods=['GET'])
def get_subject(id):
    subject = Subject.query.get_or_404(id)
    return jsonify(subject.to_dict())

# Create a new Subject
@app.route('/subjects', methods=['POST'])
def create_subject():
    data = request.json
    subject = Subject(
        sj_id=data.get('sj_id'),
        sj_name=data.get('sj_name')
    )
    db.session.add(subject)
    db.session.commit()
    return jsonify(subject.to_dict()), 201

# Update Subject
@app.route('/subjects/<int:id>', methods=['PUT'])
def update_subject(id):
    subject = Subject.query.get_or_404(id)
    data = request.json
    subject.sj_id = data.get('sj_id', subject.sj_id)
    subject.sj_name = data.get('sj_name', subject.sj_name)
    db.session.commit()
    return jsonify(subject.to_dict())

# Delete Subject
@app.route('/subjects/<int:id>', methods=['DELETE'])
def delete_subject(id):
    subject = Subject.query.get_or_404(id)
    db.session.delete(subject)
    db.session.commit()
    return jsonify({'message': 'Deleted successfully'})

# ✅ Run server
if __name__ == '__main__':
    app.run(debug=True)