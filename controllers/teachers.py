from flask import *

from models.teachers import TeacherDB as teacherDB 
from randomID import generate
teachers = Blueprint('teachers', __name__, template_folder ='templates')

@teachers.route("/teachers/authenticate", methods = ["POST"])
def authenticate_teacher():
    login = request.form
    #authenticate login information
    if login["username"] == "pldefense@gmail.com" and login["password"] == "pldefense":
        session["admin"] = True
        return redirect(url_for("home"))
    
    resuklt = teacherDB.authenticateTeacher(login["username"], login["password"]) 
    if resuklt == None:
        flash("Incorrect password or username.", "teacher_login")
        #back to login
    else:
        session["teacher"] = resuklt
        return redirect(url_for("teachers.teacher_main")) 

    return redirect(url_for("teacher_login"))

@teachers.route("/teachers", methods = ["GET"])
def get_all_teachers():
    
    return teacherDB.get_all_teachers()

@teachers.route("/teachers/<id>", methods = ["GET"])
def get_teacher(id):
    
    return teacherDB.get_teacher(id)


@teachers.route("/teachers/<id>", methods = ["POST"])
def add_teachers(id):
    user_data = request.form
    f = request.files['profile-name']
    newfilepath = "./QRCodes/ProfileImages/"+f.filename
    f.save(newfilepath)
    res = teacherDB.add_techers(id, user_data, newfilepath)
    flash(res[0]["response"], "teacher_success")
    return redirect(url_for("registration"))

@teachers.route("/teachers-update/", methods = ["POST"])
def add_teachers_update():
    user_data = request.form
    f = request.files['profile-name']
    newfilepath = "./QRCodes/ProfileImages/"+ str(generate())+f.filename
    f.save(newfilepath)
    print(user_data)
    res = teacherDB.add_techers_update(user_data["id"], user_data, newfilepath)
    flash("Teacher information successfully updated.", "teacher_success")
    return redirect(url_for("teachers.update_teacher_page", id = user_data["id"]))

@teachers.route("/update/teacher/<id>", methods = ["GET"])
def update_teacher_page(id):
    teacher_data = teacherDB.get_teacher(id)
    return render_template("updateTeacher.html", stdnum = id, info = teacher_data)

@teachers.route("/teachers/<id>", methods = ["PATCH"])
def update_teacher(id):
    user_data = json.loads(request.data)
    teacherDB.update_teacher(id, user_data)
    return redirect(url_for("teachers"))

@teachers.route("/teachers/forgot", methods = ["POST"])
def update_teacher_forgot():
    user_data = dict(request.form)
    res = teacherDB.doesExists(user_data["std_id"])
    if not res:
        flash("Teacher doesn't exist.","teacher_success")
        redirect(url_for("teacher_login"))

    #print(user_data["username"], res["login_details"]["username"])
    #print(user_data["pass"], res["login_details"]["password"])

    if user_data["username"] == res["login_details"]["username"] and user_data["oldpass"] == res["login_details"]["password"]:
        teacherDB.update_teacher(user_data["std_id"], {
            "login_details": {
                "username": res["login_details"]["username"],
                "password":user_data["pass"]
            }
        })
        
        flash("Your password is now updated. Please try logging in.", "teacher_success")
    else:
        flash("Account details are incorrect.", "teacher_success")
    return redirect(url_for("teacher_login"))

@teachers.route("/teachers/forgot/verified", methods = ["POST"])
def update_verified_forgot():
    user_data = dict(request.form)

    print(user_data)
    teacherDB.update_teacher(user_data["stdnum"], {
            "login_details": {
                "username":user_data["stdemail"],
                "password":user_data["pass"]    
            }
        })
    flash("Your password is now updated. Please try logging in.", "student_success")
    return redirect(url_for("teacher_login"))

@teachers.route("/teachers/<id>" , methods = ["DELETE"])
def delete_teacher(id):
    teacherDB.delete_teacher(id)
    return redirect(url_for("teachers"))

@teachers.route("/teachers/update", methods = ["POST"])
def update_student_info():
    user_data = dict(request.form)
    teacherDB.update_teacher(user_data["std_id"], {
        "login_details": {
            "username":user_data["username"],
            "password":user_data["pass"]
        }
    })
    return redirect(url_for("students"))
@teachers.route("/teacher/main")
def teacher_main():
    if "teacher" in session:
        return render_template("teacher-main.html" , std_info = session["teacher"])
    return redirect(url_for("teacher_login"))

@teachers.route("/teacher/logout")
def teacher_logout():
    session.clear()
    return redirect(url_for("teacher_login"))


@teachers.route("/teachers/admin/update", methods = ["POST"])
def update_teachers_admin():
    user_data = dict(request.form)
    
    newdata = {
            "login_details":{
                "username": user_data["username"],
                "password": user_data["oldpass"]
            }
        }
    
    if user_data["username"] == user_data["oldusername"]:
        result = teacherDB.update_teacher(user_data["id"], newdata)
        flash("Login information was successfully updated.", "teachers")
        print(result)
    else:
        if teacherDB.doesEmailExists(user_data["username"]):
            flash("The inserted email address was already used by another teacher.", "teachers")
        else:

            flash("Login information was successfully updated.", "teachers")
            result = teacherDB.update_teacher(user_data["id"], newdata)
            print(result)
    return redirect(url_for("teachers"))
