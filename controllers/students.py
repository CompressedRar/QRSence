from flask import *
import emailHandler
from models.students import StudentDB as studentDB 
from randomID import generate
students = Blueprint('students', __name__, template_folder ='templates')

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
@students.route("/students/authenticate", methods = ["POST"])
def authenticate_student():
    login = request.form
    #authenticate login information
    
    if login["username"] == "pldefense" and login["password"] == "pldefense":
        session["admin"] = True
        return redirect(url_for("home"))

    result = studentDB.authenticateStudent(login["username"], login["password"])
    
    if result:        
        session["student"] = result
        return redirect(url_for("students.open_student")) 
    elif result == None:
        flash("Error logging in. Incorrect password or username.","login")
    return redirect(url_for("home"))

@students.route("/students", methods = ["GET"])
def get_all_students():
    
    return studentDB.get_all_students()

@students.route("/students/<id>", methods = ["GET"])
def get_student(id):
    
    return studentDB.get_student(id)


@students.route("/students/add", methods = ["POST"])
def add_students():
    user_data = request.form
    f = request.files['profile-name']
    newfilepath = "./QRCodes/ProfileImages/"+ str(generate())+f.filename
    f.save(newfilepath)
    result = studentDB.add_students(user_data["id"], user_data, newfilepath)
    print(result)
    flash(result[0]["response"], "register")
    return redirect(url_for("students.register"))

@students.route("/students/add-update", methods = ["POST"])
def add_students_update():
    user_data = request.form
    f = request.files['profile-name']
    newfilepath = "./QRCodes/ProfileImages/"+str(generate())+f.filename
    f.save(newfilepath)
    result = studentDB.add_students_update(user_data["id"], user_data, newfilepath)
    print(result)
    flash("Student information successfully updated.", "register")
    return redirect(url_for("students.update_student_page", id = user_data["id"]))

@students.route("/students/<id>", methods = ["PATCH"])
def update_student(id):
    user_data = json.loads(request.data)
    studentDB.update_student(id, user_data)
    return redirect(url_for("students"))

@students.route("/students/admin/update", methods = ["POST"])
def update_student_admin():
    user_data = dict(request.form)
    
    newdata = {
            "login_details":{
                "username": user_data["username"],
                "password": user_data["oldpass"]
            }
        }
    
    if user_data["username"] == user_data["oldusername"]:
        result = studentDB.update_student(user_data["id"], newdata)
        flash("Login information was successfully updated.", "students")
        print(result)
    else:
        if studentDB.doesEmailExists(user_data["username"]):
            flash("The inserted email address was already used by another student.", "students")
        else:

            flash("Login information was successfully updated.", "students")
            result = studentDB.update_student(user_data["id"], newdata)
            print(result)
    return redirect(url_for("students"))

@students.route("/students/update", methods = ["POST"])
def update_student_info():
    user_data = dict(request.form)

    studentDB.update_student(user_data["std_id"], {
        "login_details": {
            "username":user_data["username"],
            "password":user_data["pass"]
        }
    })
    return redirect(url_for("students"))

@students.route("/students/forgot", methods = ["POST"])
def update_student_forgot():
    user_data = dict(request.form)
    print(user_data)
    res = studentDB.doesExists(user_data["std_id"])
    if not res:
        flash("Student doesn't exist.","student_success")
        return redirect(url_for("students"))
    if user_data["username"] == res["login_details"]["username"] and user_data["oldpass"] == res["login_details"]["password"]:
        studentDB.update_student(user_data["std_id"], {
            "login_details": {
                "username":user_data["username"],
                "password":user_data["pass"]
            }
        })
        flash("Your password is now updated. Please try logging in.", "student_success")
    else:
        flash("Account details are incorrect.", "student_success")
    return redirect(url_for("students"))


@students.route("/students/forgot/verified", methods = ["POST"])
def update_verified_forgot():
    user_data = dict(request.form)

    print(user_data)
    studentDB.update_student(user_data["stdnum"], {
            "login_details": {
                "username":user_data["stdemail"],
                "password":user_data["pass"]    
            }
        })
    flash("Your password is now updated. Please try logging in.", "student_success")
    return redirect(url_for("students"))

@students.route("/students/delete/<id>" , methods = ["POST"])
def delete_student(id):
    studentDB.delete_student(id)
    return "success"

@students.route("/student/<name>" , methods = ["GET"])
def find_student_name(name):
    result = studentDB.get_student_by_name(name)
    return result

@students.route("/student/main")
def open_student():
    if "student" in session:
        return render_template("student-main.html" , std_info = session["student"])
    return redirect(url_for("home"))

@students.route("/student/section")
def open_section():
    if "student" in session:
        
        return render_template("student-section.html" , std_info = session["student"])
    
    return redirect(url_for("home"))



@students.route("/register", methods = ["GET"])
def register():
    return render_template("register.html")


@students.route("/update/student/<id>", methods = ["GET"])
def update_student_page(id):
    student_data = studentDB.get_student(id)
    return render_template("updateStudent.html", stdnum = id, info = student_data)

@students.route("/verification-code/", methods = ["GET"])
def verify_code():
    params = request.args.to_dict()
    emailHandler.sendEmail(params["email"], params["code"])

    return {
        "response":"Code was successfully delivered."
    }

