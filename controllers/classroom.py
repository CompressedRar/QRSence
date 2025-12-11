from flask import *
import random
from models.classroom import Classroom as classroom 
import time
from testmodels import get_classroom_report as generate
from testmodels import getClassAttendance as generateAttendance

classrooms = Blueprint('classrooms', __name__, template_folder ='templates')

@classrooms.route("/classroom/add/", methods = ["POST"])
def add_classroom():
    data = request.form
    print(data)
    result = classroom.add_classroom(data)
    flash(result[0]["response"], "classroom")
    return redirect(url_for("sessions"))

@classrooms.route("/classroom/teacher/add/", methods = ["POST"])
def add_classroom_by_teacher():
    data = dict(request.form)
    print(data)
    result = classroom.add_classroom(data)
    flash(result[0]["response"], "classroom")
    return redirect(url_for("teachers.teacher_main"))

@classrooms.route("/classroom/update/", methods = ["POST"])
def update_classroom():
    data = dict(request.form)
    data["verification"] = {
        "start":data["start"],
        "duration":data["duration"],
        "verified": True
    }
    print(data)
    result = classroom.update_classroom(data["id"],data)
    print(result)
    flash(result[0]["response"], "classroom")
    return redirect(url_for("sessions"))

@classrooms.route("/classroom/deny/", methods = ["POST"])
def delete_classroom():
    data = dict(json.loads(request.data))
    classroom.delete_classroom(data["classroom_id"])
    flash("You denied the application for a classroom.", "classroom")
    return redirect(url_for("sessions"))

@classrooms.route("/class/add/", methods = ["POST"])
def add_class():
    data = request.form
    rewsult = classroom.add_class(data)
    flash(rewsult[0]["response"], "class")
    return redirect(url_for("classrooms.open_classroom", id = dict(data)["classroom_id"]))

@classrooms.route("/class/add/byteacher", methods = ["POST"])
def add_class_teacher():
    data = request.form
    rewsult = classroom.add_class(data)
    flash(rewsult[0]["response"], "class")
    return redirect(url_for("classrooms.open_classroom_by_teacher", id = dict(data)["classroom_id"]))

@classrooms.route("/classroom/open/<id>", methods = ["GET"])
def open_classroom(id):
    data = json.loads(classroom.get_classroom(id))
    print(data)
    return render_template("current_session.html", classroom_details = data)

@classrooms.route("/classroom/openbyteacher/<id>", methods = ["GET"])
def open_classroom_by_teacher(id):
    data = json.loads(classroom.get_classroom(id))
    print(data)
    return render_template("open-classroom.html", classroom_details = data)

@classrooms.route("/classroom/waitinglist/", methods = ["POST"])
def add_student_to_waiting():
    data = request.form
    print(data)
    result = classroom.add_to_waiting_list(data["classroom_id"], data["std_id"]) 
    flash(result, "classroom")
    flash("A student requested an access to this classroom.", "class")
    return redirect(url_for("students.open_student", std_info = session["student"]))

@classrooms.route("/classroom/verifystudent/", methods = ["POST"])
def admit_student_to_classroom():
    data = request.form
    print(data)
    result = classroom.verify_student(data["classroom_id"], data) 
    flash(result, "class")
    return redirect(url_for("classrooms.open_classroom",id = data["classroom_id"]))

@classrooms.route("/classroom/removefromwaiting/", methods = ["POST"])
def remove_student_from_classroom():
    data = request.form
    print(data)
    result = classroom.remove_from_waitinglist(data["classroom_id"], data['id']) 
    flash(result, "class")
    return redirect(url_for("classrooms.open_classroom",id = data["classroom_id"]))

@classrooms.route("/classroom/verifystudent/byteacher", methods = ["POST"])
def admit_student_to_classroom_by_teacher():
    data = request.form
    print(data)
    result = classroom.verify_student(data["classroom_id"], data) 
    flash(result, "class")
    return redirect(url_for("classrooms.open_classroom_by_teacher",id = data["classroom_id"]))

@classrooms.route("/classroom/removefromwaiting/byteacher", methods = ["POST"])
def remove_student_from_classroom_by_teacher():
    data = request.form
    print(data)
    result = classroom.remove_from_waitinglist(data["classroom_id"], data['id']) 
    flash(result, "class")
    return redirect(url_for("classrooms.open_classroom_by_teacher",id = data["classroom_id"]))

@classrooms.route("/class/present/", methods = ["POST"])
def enter_class():
    data = request.data
    print(data)

@classrooms.route("/class/endearly/<ids>", methods = ["POST"])
def end_class(ids):
    #end class by id
    data = dict(request.form)
    data["status"] = "Finished"
    t = time.localtime()
    current_time = time.strftime("%H:%M", t)
    data["ended"] = current_time
    classroom.update_class(data["class_id"], data)
    classroom.absent_students(data["class_id"])

    flash("You ended the current class early.", "class")

    classromm_data = {
        "current_class_id" : "No ID"
    }

    classroom.update_classroom(data["classroom_id"], classromm_data)
    return redirect(url_for("classrooms.open_classroom",id = ids))

@classrooms.route("/class/endearly/byteacher/<ids>", methods = ["POST"])
def end_class_teacher(ids):
    #end class by id
    data = dict(request.form)
    data["status"] = "Finished"
    t = time.localtime()
    current_time = time.strftime("%H:%M", t)
    data["ended"] = current_time
    classroom.update_class(data["class_id"], data)
    classroom.absent_students(data["class_id"])

    flash("You ended the current class early.", "class")

    classromm_data = {
        "current_class_id" : "No ID"
    }

    classroom.update_classroom(data["classroom_id"], classromm_data)
    return redirect(url_for("classrooms.open_classroom_by_teacher",id = ids))

@classrooms.route("/class/endearly/", methods = ["POST"])
def end_classlater():
    #end class by id
    data = dict(json.loads(request.data))
    data["status"] = "Finished"
    t = time.localtime()
    current_time = time.strftime("%H:%M", t)
    data["ended"] = current_time
    classroom.update_class(data["class_id"], data)
    classroom.absent_students(data["class_id"])

    classromm_data = {
        "current_class_id" : "No ID"
    }
    classroom.update_classroom(data["classroom_id"], classromm_data)
    flash("The current ongoing class was closed automatically.", "class")
    return "yes"
    
@classrooms.route("/class/enter_student/<class_id>", methods = ["POST"])
def present_student(class_id):
    
    data = json.loads(request.data)
    print(data)
    try:
        
        resul = classroom.present_student(data)
        flash(resul, "class")
    except:
        print("merong kalaban")
    
    return "oks"

@classrooms.route("/classroom/verify_itself", methods = ["POST"])
def verify_classroom():
    data = dict(request.form)
    flash("You approved the application for a classroom.", "classroom")
    classroom.verify_classroom(data["id"])
    return redirect(url_for("sessions"))


@classrooms.route("/classroom/generate_report/", methods = ["GET"])
def generate_report():
    #/classroom/generate_report/?id=10&term=hello&sched
    params = request.args.to_dict()
    loob = json.loads(classroom.get_classroom(params["id"]))
    print(params)

    return {
        "link":generate(params["id"], params["term"], loob["teacher"], loob["department"], params["sched"]+" - "+params["end"],loob["name"])
    }

@classrooms.route("/classroom/generate_attendance/", methods = ["GET"])
def generate_attendance():
    #/classroom/generate_report/?id=10&term=hello&sched
    params = request.args.to_dict()
    print(params)

    return {
        "link": generateAttendance(params["id"],params["started"],params["ended"])
    }

@classrooms.route("/classroom/kick/", methods = ["POST"])
def kick_admitted():
    data = request.form
    classroom.remove_from_admitted(data["classroom_id"], data["student_id"])
    flash("You removed a student from your class.", "classroom")
    return redirect(url_for("classrooms.open_classroom_by_teacher",id = data["classroom_id"]))

@classrooms.route("/classroom/delete/this", methods = ["POST"])
def delete_the_classroom():
    data = request.form
    classroom.delete_classroom(data["classroom_ids"])
    flash("The classroom was successfully removed.", "classroom")
    return redirect(url_for("teachers.teacher_main"))

