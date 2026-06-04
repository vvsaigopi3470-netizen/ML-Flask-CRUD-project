from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from model import predict_result

app = Flask(__name__)

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Student Table
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    marks = db.Column(db.Integer, nullable=False)
    prediction = db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f"<Student {self.name}>"

# Create Database
with app.app_context():
    db.create_all()

# Home Page
@app.route('/')
def index():
    students = Student.query.all()
    return render_template('index.html', students=students)

# Add Student
@app.route('/add', methods=['GET', 'POST'])
def add_student():

    if request.method == 'POST':

        name = request.form['name']
        marks = int(request.form['marks'])

        prediction = predict_result(marks)

        student = Student(
            name=name,
            marks=marks,
            prediction=prediction
        )

        db.session.add(student)
        db.session.commit()

        return redirect(url_for('index'))

    return render_template('add.html')

# Edit Student
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):

    student = Student.query.get_or_404(id)

    if request.method == 'POST':

        student.name = request.form['name']

        marks = int(request.form['marks'])

        student.marks = marks
        student.prediction = predict_result(marks)

        db.session.commit()

        return redirect(url_for('index'))

    return render_template('edit.html', student=student)

# Delete Student
@app.route('/delete/<int:id>')
def delete_student(id):

    student = Student.query.get_or_404(id)

    db.session.delete(student)
    db.session.commit()

    return redirect(url_for('index'))

# Run Application
if __name__ == '__main__':
    app.run(debug=True)