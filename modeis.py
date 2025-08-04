from flask_sqlalchemy import SQLAlchemy 
from flask import Flask, request, jsonify
from flask_cors import CORS 
app = Flask(__name__)
CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:SpvcComPo2@122.154.74.198:51046/CP006'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# สร้าง Model สำหรับ student
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    student_class = db.Column(db.String(20))
    number = db.Column(db.Integer)
    age = db.Column(db.Integer)
    village = db.Column(db.String(20))
    gpa = db.Column(db.Float)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "class": self.student_class,
            "number": self.number,
            "age": self.age,
            "village": self.village,
            "gpa": self.gpa
        }

# สร้างตาราง
with app.app_context():
    db.create_all()

# CRUD Routes

# ✅ Read All
@app.route('/students', methods=['GET'])
def get_students():
    students = Student.query.all()
    return jsonify([s.to_dict() for s in students])

# ✅ Read One
@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    student = Student.query.get_or_404(id)
    return jsonify(student.to_dict())

# ✅ Create
@app.route('/students', methods=['POST'])
def create_student():
    data = request.json
    student = Student(
        name=data['name'],
        student_class=data['class'],
        number=data['number'],
        age=data['age'],
        village=data['village'],
        gpa=data['gpa']
    )
    db.session.add(student)
    db.session.commit()
    return jsonify(student.to_dict()), 201

# ✅ Update
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    student = Student.query.get_or_404(id)
    data = request.json
    student.name = data['name']
    student.student_class = data['class']
    student.number = data['number']
    student.age = data['age']
    student.village = data['village']
    student.gpa = data['gpa']
    db.session.commit()
    return jsonify(student.to_dict())

# ✅ Delete
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return jsonify({'message': 'Deleted'})

# เริ่มเซิร์ฟเวอร์
if __name__ == '__main__':
    app.run(debug=True)