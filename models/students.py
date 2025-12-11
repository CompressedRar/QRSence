from flask import *
from FireBaseImage.FirebaseConfig import *
from FireBaseImage.ProfileManager import ProfileManager as profile
from randomID import generate
import time
ref = db.reference("/accounts/users")


"""
student_info = {
    "fullName" : "John Doe",
    "year_section" : "3B",
    "profile_pic_link" : "link",
    "qr_link" : "qrlink",
    "login_details": {
        "username" : "user",
        "password" : "password",
        "fingerprint" : "randomshiz"
    },
    "personal_details: {
        "age" : "99",
        "sex" : "morf",
        "address" : "completeaddress",
        "email" : "0922nog2nog"
    }
    
}

"""
class StudentDB:
        
    def get_total_students():
        all_users = ref.get()
        return len(all_users)


    def get_all_students():
        all_users = ref.get()
        print(all_users)
        return jsonify(all_users)
    
    def doesExists(id):
        all_users = ref.get()
        if id in dict(all_users).keys():
            return StudentDB.get_student(id)
        return False
    
    def doesEmailExists(email):
        all_users = ref.get()
        for i,e in dict(all_users).items():
            if e["login_details"]["username"] == email:
                return True                
        return False

    def get_student(id):
        all_users = ref.child(id).get()
        return dict(all_users)
    
    def get_student_by_name(name):
        all_users = ref.get()
        found_user = "" 
        for i, e in dict(all_users).items():
            if name == e["fullName"]:
                found_user = ref.child(i).get()
        return jsonify(found_user)


    def add_students(id, user_data, image_path):
        
        find_user = ref.child(id).get()
        if find_user :
            return {
                "response": "Student number was already taken."
            }, 400
        
        if StudentDB.doesEmailExists(user_data["username"]):
            return {
                "response": "Email address number was already taken."
            }, 400

        if "firstname" not in user_data or "lastname" not in user_data or "year" not in user_data or "course" not in user_data or "section" not in user_data or "username" not in user_data or "password" not in user_data or "fingerprint" not in user_data:
            return {
                "response": "Incomplete request data."
            }, 300
        
        print(user_data)
        t = time.localtime()
        current_time = time.strftime("%D %H:%M", t)
        #profile link here must come from firebase link 
        all_users = ref.child(id)
        link = profile.upload_Profile(str(id)+str(generate()), image_path)
        all_users.set({
            "givenname":user_data["firstname"].replace(".",""),
            "middlename":user_data["middlename"].replace(".",""),
            "lastname":user_data["lastname"].replace(".",""),
            "fullName": user_data["firstname"].replace(".","") + " " +user_data["middlename"].replace(".","") + " " +user_data["lastname"].replace(".",""),
            "year_section": user_data["course"] +"-"+ user_data["year"] + user_data["section"],
            "profile_pic_link": link,
            "login_details": {
                "username" : user_data["username"],
                "password" :user_data["password"],
                "fingerprint" : user_data['fingerprint']
            },
            "personal_details": {
                "age" : user_data["age"],
                "sex" : user_data["sex"],
                "address" : user_data["address"],
                "email" : user_data["email"]
            },
            "user_type": "student",
            "lates":0,
            "absents":0,
            "presents":0,
            "history":[{"info":"This account is created.","date": current_time}]
        })

        return {
            "response": "Student successfully created."
        }, 200
    
    def add_students_update(id, user_data, image_path):
    
        if "firstname" not in user_data or "lastname" not in user_data or "year" not in user_data or "course" not in user_data or "section" not in user_data or "username" not in user_data or "password" not in user_data or "fingerprint" not in user_data:
            return {
                "response": "Incomplete request data."
            }, 300
        
        print(user_data)
        t = time.localtime()
        current_time = time.strftime("%D %H:%M", t)
        #profile link here must come from firebase link 
        all_users = ref.child(id)
        link = profile.upload_Profile(str(id)+str(generate()), image_path)
        all_users.set({
            "givenname":user_data["firstname"].replace(".",""),
            "middlename":user_data["middlename"].replace(".",""),
            "lastname":user_data["lastname"].replace(".",""),
            "fullName": user_data["firstname"].replace(".","") + " " +user_data["middlename"].replace(".","") + " " +user_data["lastname"].replace(".",""),
            "year_section": user_data["course"] +"-"+ user_data["year"] + user_data["section"],
            "profile_pic_link": link,
            "login_details": {
                "username" : user_data["username"],
                "password" :user_data["password"],
                "fingerprint" : user_data['fingerprint']
            },
            "personal_details": {
                "age" : user_data["age"],
                "sex" : user_data["sex"],
                "address" : user_data["address"],
                "email" : user_data["email"]
            },
            "user_type": "student",
            "lates":0,
            "absents":0,
            "presents":0,
            "history":[{"info":"This account is created.","date": current_time}]
        })

        return {
            "response": "Student successfully created."
        }, 200

    def update_student(id, user_data):
        find_user = ref.child(id)
        if not find_user:
            return jsonify({
                "response": "User cannot be found."
            }), 400

        
        if "fullName" in user_data:
            find_user.update({
                "fullName" : user_data["fullName"]
            })

        if "year_section" in user_data:
            find_user.update({
                "year_section" : user_data["year_section"]
            })
        
        if "login_details" in user_data:
            find_user.update({
                "login_details" : user_data["login_details"]
            })
        
        if "personal_details" in user_data:
            find_user.update({
                "personal_details" : user_data["personal_details"]
            })
        
        if "fullName" not in user_data and "year_section" not in user_data and "login_details" not in user_data and "personal_details" not in user_data: 
            return {
                "response": "You do not have any information to update"
            }, 300

        return {
            "response": "Information successfully updated"
        }, 200


    def delete_student(id):
        recycle = db.reference("/accounts/recycle")
        all_users = ref.child(id).get()
        
        classesall = dict(db.reference("/classrooms").get())

        for i, e in classesall.items():
            admitted = list(e["admitted_students"])
            for student in admitted:
                if student["id"] == id:
                    admitted.remove(student)
            db.reference("/classrooms").child(i).update({
                "admitted_students": admitted
            })

        recycle.push(all_users)
        print(all_users)
        ref.child(id).delete()
        return {
            "response": "Information deleted"
        }, 200
    

    def checkUsername(username):
        all_students = ref.get()

        for i in all_students:
            if i == None:
                continue

            if i["login_details"]["username"] == username:
                return True
        
        return False


    def authenticateStudent(std_username, std_password): 
        all_students = ref.get()
        print(all_students)
        for i,e in dict(all_students).items():
            if i == None:
                break
            
            if e["login_details"]["username"] == std_username and  e["login_details"]["password"] == std_password:
                return {
                    "studentno" : i,
                    "info":e 
                }

        return None
