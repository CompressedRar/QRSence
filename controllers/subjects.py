from flask import *
import random
from models.subjects import SubjectDB as subjectDB 

subjects = Blueprint('subjects', __name__, template_folder ='templates')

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
@subjects.route("/subjects/add", methods = ["POST"])
def add_subject():
    data = json.loads(request.data)
    print(data)
    subjectDB.add_subject(data["subject"],data)
    flash("The subject was successfully added.", "subject")   
    return redirect(url_for("subjects"))

@subjects.route("/subjects/remove", methods = ["POST"])
def remove_subject():
    data = dict(request.form)
    print(data)
    subjectDB.delete_subject(data["subject_id"])
    flash("The subject was successfully removed.", "subject")
    return redirect(url_for("subjects"))

@subjects.route("/subjects/update", methods = ["POST"])
def update_subject():
    data = json.loads(request.data)
    print(data)
    subjectDB.add_subject(data["subject"],data)
    flash("The subject was successfully updated.", "subject")   
    return redirect(url_for("subjects"))
