from flask import *
import random
from models.sessions import SessionDB as sessionDB 

sessiones = Blueprint('sessions', __name__, template_folder ='templates')

"""
student_info = {
    "fullName" : "John Doe",
    "year_section" : "3B",
    "profile_pic_link" : "link" 
    "login_details": {
        "username" : "user",
        "password" : "password",
        "confirmPassword" : "confirmPassword",
        "fingerprint" : "randomshiz"
    }
}

"""
@sessiones.route("/sessions/add/", methods = ["POST"])
def add_session():
    data = request.form
    id = random.random() * 1000000
    print(data)
    sessionDB.add_session(str(int(id)),data)

    return redirect(url_for("sessions"))

#no purpose
@sessiones.route("/sessions/open/<id>", methods = ["GET"])
def open_session(id):

    return render_template("current_session.html", ids = id, sessioninfo = json.loads(sessionDB.get_active_session_by_id(id)))

    
@sessiones.route("/sessions/all_sessions", methods = ["GET"])
def get_all_sessions():
    return sessionDB.get_all_sessions()

@sessiones.route("/sessions/insert/<id>", methods = ["POST"])
def update_student(id):
    print(type(json.loads(request.data)))
    sessionDB.present_student(id, json.loads(json.loads(request.data)))
    return "success"