from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)


# Database configuration

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"


db = SQLAlchemy(app)




# Creating table model

class Student(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100)
    )

    marks = db.Column(
        db.Integer
    )



@app.route("/")
def home():

    students = Student.query.all()

    return render_template(
        "index.html",
        students=students
    )



@app.route("/add", methods=["POST"])
def add_student():

    name = request.form["name"]

    marks = request.form["marks"]


    student = Student(
        name=name,
        marks=marks
    )


    db.session.add(student)

    db.session.commit()


    return home()



if __name__ == "__main__":

    app.run(debug=True)