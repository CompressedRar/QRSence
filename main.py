from flask import *
from datetime import *
from flask_sqlalchemy import *
from requests import request
from firebase import firebase

#mvc structure import here
from models.students import StudentDB
from models.sessions import SessionDB
from models.teachers import TeacherDB
from models.subjects import SubjectDB
from models.classroom import Classroom

from controllers.students import *
from controllers.sessions import *
from controllers.teachers import *
from controllers.subjects import *
from controllers.classroom import *

app = Flask(__name__)
app.config['SECRET_KEY'] = "jkhaaf"
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days = 31)
app.config['SESSION_PERMANENT'] = True
app.config["MAX_COOKIE_SIZE"] = 10000

#register blueprints here
app.register_blueprint(students)
app.register_blueprint(sessiones)
app.register_blueprint(teachers)
app.register_blueprint(subjects)
app.register_blueprint(classrooms)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///master.sqlite3'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

with app.app_context():
    pass

@app.before_request
def make_session_permanent():
    pass

@app.route("/" , methods = ["GET"])
def home():
    if "admin" in session:
        return redirect(url_for("dashboard"))
    
    if "student" in session:
        return redirect(url_for("students.open_student"))
    return render_template("login.html")

@app.route("/teacher/login" , methods = ["GET"])
def teacher_login():
    if "teacher" in session:
        return redirect(url_for("teachers.teacher_main"))
    return render_template("teacher-login.html")

@app.route("/dashboard", methods = ["GET"])
def dashboard():
    if "admin" in session:
        return render_template("dashboard.html")
    return redirect(url_for("home"))

@app.route("/sessions", methods = ["GET"])
def sessions():
    if "admin" in session:
        return render_template("sessions.html")
    return redirect(url_for("home"))

@app.route("/subjects", methods = ["GET"])
def subjects():
    if "admin" in session:
        return render_template("subjects.html")
    return redirect(url_for("home"))
    

@app.route("/student_accounts", methods = ["GET"])
def students():
    if "admin" in session:
        return render_template("students.html")
    return redirect(url_for("home"))
    

@app.route("/teacher_accounts", methods = ["GET"])
def teachers():
    if "admin" in session:
        return render_template("teachers.html")
    return redirect(url_for("home"))
    
    

@app.route("/test_scan", methods = ["GET"])
def scan():
    return render_template("testScanQR.html")

@app.route("/registration", methods = ["GET"])
def registration():
    return render_template("register-teacher.html")

@app.route("/logout", methods = ["GET"])
def logout():
    session.clear()
    return redirect(url_for("home"))

#student main routes

if __name__ == "__main__": 

    app.run(host="0.0.0.0",port=5000)

