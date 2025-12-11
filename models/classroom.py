from flask import *
from FireBaseImage.FirebaseConfig import *
from FireBaseImage.ProfileManager import ProfileManager as profile

import datetime
import time
import randomID
import asyncio

ref = db.reference("/classrooms")
class_ref = db.reference("/classes")


"""
classroom_info = { 
    "name": "CSC5 3B",
    "deparment":"",
    "subject" : "PL101",
    "teacher" : "Jerimy",
    "admitted_students" : [
    {"name":"Kenjhon Navos","accepted_date":"12/12/24", "section": "BSCS-3B"}],
    "waiting_list" : [],
    "verification": {
        "verified":false,
        "start" : "user" (browser based time),
        "duration" : "password",
    }
    "id": random,
    "late_time": "after start",
    "class_code": random,
}
"""


"""
classes = {
    "classroom_id": 10101010,
    "term": ["prelim","midterm","final"],
    "lates":[],
    "presents":[],
    "absents":[],
    "students":[],
    "started": browser time,
    "teacher": "Jerimy",
    "date": browser date
    "geolocation": {latitude : 0, longitude: 0},
    "status":[Ongoing, Finished]
}
"""
class Classroom:
    
    def get_all_classroom():
        all_users = ref.get()
        print(all_users)
        return jsonify(all_users)

    def get_classroom(id):
        all_users = ref.child(id).get()
        return json.dumps(all_users)
    
    def get_class(id):
        all_users = class_ref.child(id).get()
        return json.dumps(all_users)

    def add_classroom(classroom_data):
        
        if "subject" not in classroom_data or "teacher" not in classroom_data or "name" not in classroom_data or "late_time" not in classroom_data:
            return {
                "response": "Incomplete request data."
            }, 300

        print(classroom_data["teacher"])
        newClassID = randomID.generate()
        newClassroom = ref.child(newClassID)
        newClassroom.set({ 
            "name": classroom_data["name"],
            "subject" : classroom_data["subject"],
            "teacher" : classroom_data["teacher"],
            "department" : classroom_data["department"],
            "admitted_students" : [{"fullName":"none","section":"none","id":"none"}],
            "waiting_list" : [{"fullName":"none","section":"none"}],
            "verification": {
                "verified": True,
                "start" : classroom_data["start"],
                "duration" : classroom_data["duration"],
            },
            "id": newClassID,
            "late_time": classroom_data["late_time"],
            "class_code": randomID.generate(),
            "current_class_id":"No ID"
        })

        return {
            "response": "Classroom successfully created."
        }, 200
    
    def add_class(classroom_data):    

        
        classess = dict(class_ref.get())
        for i,e in classess.items():
            if e["status"] == "Ongoing" and classroom_data["classroom_id"] == e["classroom_id"]:
                print("ONE")
                ref.child(classroom_data["classroom_id"]).update({
                    "current_class_id" : i
                })
                return {
                    "response": "There can only be one ongoing class."
                }, 300    
            
        if "classroom_id" not in classroom_data or "term" not in classroom_data  or "started" not in classroom_data or "teacher" not in classroom_data or "date" not in classroom_data or "latitude" not in classroom_data or "longitude" not in classroom_data:
            return {
                "response": "Incomplete request data."
            }, 300  

        classroomAdmittedStudents = list(ref.child(classroom_data["classroom_id"]).child("admitted_students").get())
        for i in classroomAdmittedStudents:
            i["status"] = "Absent"
        print(classroomAdmittedStudents)
        newClassID = randomID.generate()
        newClass = class_ref.child(newClassID)
        newClass.set({
            "id":newClassID,
            "classroom_id": classroom_data["classroom_id"],
            "term": classroom_data["term"],
            "lates":{"none":{"name":"none", "year_section":"none"}},
            "presents":{"none":{"name":"none", "year_section":"none"}},
            "absents":{"none":{"name":"none", "year_section":"none"}},
            "students":classroomAdmittedStudents,
            "started": classroom_data["started"],
            "teacher": classroom_data["teacher"],
            "date": classroom_data["date"],
            "geolocation": {
                "latitude": classroom_data["latitude"],
                "longitude": classroom_data["longitude"]
            },
            "ended":"Currently Ongoing",
            "status":"Ongoing"
        })

        classess = dict(class_ref.get())
        for i,e in classess.items():
            if e["status"] == "Ongoing" and classroom_data["classroom_id"] == e["classroom_id"]:
                print("ONE")
                ref.child(classroom_data["classroom_id"]).update({
                    "current_class_id" : i
                })
                return {
                    "response": "There can only be one ongoing class."
                }, 300 
        return {
            "response": "Class successfully created."
        }, 200

    def add_to_waiting_list(classroom_id, student_id):
        """
        student = {
            "name": "Jerimy Test Lumibao"
        }
        """
        if classroom_id not in dict(ref.get()):
            return "Classroom does not exists."
    

        t = time.localtime()
        current_time = time.strftime("%D %H:%M", t)
        student = dict(db.reference("/accounts/users").child(student_id).get())
        student["id"] = student_id

        student_notifications = list(db.reference("/accounts/users").child(student_id).child("history").get())
        student_notifications.append({
            "date":current_time,
            "info":"You sent a request to join a classroom."
        })

        

        classroom = ref.child(classroom_id)
        all_waiting = list(classroom.child("waiting_list").get())
        all_admitted = list(classroom.child("admitted_students").get())

        
        for i in all_waiting:
            if i['fullName'] == "none":
                continue
            print(i['id'], student['id'])
            if i['fullName'] == student['fullName'] and i['id'] == student['id']:
                return "You already applied for this class."
            
        for i in all_admitted:
            if i['fullName'] == "none":
                continue
            print(i['id'], student['id'])
            if i['fullName'] == student['fullName'] and i['id'] == student['id']:
                return "You already admitted to this class."
            
        all_waiting.append(student)

        classroom.update({
            "waiting_list":all_waiting
        })

        db.reference("/accounts/users").child(student_id).update({
            "history": student_notifications
        })
        return "The request was processed."
    
    def remove_from_admitted(classroom_id, student_id):
        classroom = ref.child(classroom_id)
        waitinglist = list(classroom.child("admitted_students").get())
        
        for i in waitinglist:
            print(i["id"], student_id)
            if i['fullName'] == "none":
                continue
            if i["id"] == student_id:
                
                waitinglist.remove(i)

        classroom.update({
            "admitted_students": waitinglist
        })

    def remove_from_waitinglist(classroom_id, student_id):
        classroom = ref.child(classroom_id)
        waitinglist = list(classroom.child("waiting_list").get())

        for i in waitinglist:
            if i['fullName'] == "none":
                continue
            if i["id"] == student_id:
                waitinglist.remove(i)

        classroom.update({
            "waiting_list": waitinglist
        })

        t = time.localtime()
        current_time = time.strftime("%D %H:%M", t)
        student = dict(db.reference("/accounts/users").child(student_id).get())

        student_notifications = list(db.reference("/accounts/users").child(student_id).child("history").get())
        student_notifications.append({
            "date":current_time,
            "info":"Your request to enter the classroom was denied."
        })
        db.reference("/accounts/users").child(student_id).update({
            "history": student_notifications
        })

        return "Student successfully removed."


    def verify_student(classroom_id, student):
        """
        student = {
            "name": "Jerimy Test Lumibao"
        }
        """
        classroom = ref.child(classroom_id)
        all_admitted = list(classroom.child("admitted_students").get())
        all_admitted.append(student) #galing sa waiting
        classroom.update({
            "admitted_students":all_admitted
        })
        print(student,"nadagdag")
        all_waiting = list(classroom.child("waiting_list").get())

        for i in all_waiting:
            if i["fullName"] == student["fullName"] and i["year_section"] == student["year_section"] and i["id"] == student["id"]:
                all_waiting.remove(i)
                print("nabura")

        classroom.update({
            "waiting_list":all_waiting
        })

        t = time.localtime()
        current_time = time.strftime("%D %H:%M", t)

        student_notifications = list(db.reference("/accounts/users").child(student["id"]).child("history").get())
        student_notifications.append({
            "date":current_time,
            "info":"Your request to enter the classroom has been accepted."
        })
        db.reference("/accounts/users").child(student["id"]).update({
            "history": student_notifications
        })

        return "Student successfully accepted."

        

    def update_class(id, user_data):
        classroom = class_ref.child(id)
        if not classroom:
            return jsonify({
                "response": "Class cannot be found."
            }), 400

        if "term" in user_data:
            classroom.update({
                "term" : user_data["term"]
            })

        if "lates" in user_data:
            classroom.update({
                "lates" : user_data["lates"]
            })
        
        if "presents" in user_data:
            classroom.update({
                "presents" : user_data["presents"]
            })
        
        if "absents" in user_data:
            classroom.update({
                "absents" : user_data["absents"]
            })
        
        if "status" in user_data:
            classroom.update({
                "status" : user_data["status"]
            })

        if "ended" in user_data:
            classroom.update({
                "ended" : user_data["ended"]
            })
        if "term" not in user_data and "lates" not in user_data and "presents" not in user_data and "absents" not in user_data and "status" not in user_data: 
            return {
                "response": "You do not have any information to update"
            }, 300

        return {
            "response": "Information successfully updated"
        }, 200


    def update_classroom(id, user_data):
        classroom = ref.child(id)
        if not classroom:
            return jsonify({
                "response": "Classroom cannot be found."
            }), 400

        if "name" in user_data:
            classroom.update({
                "name" : user_data["name"]
            })

        if "subject" in user_data:
            classroom.update({
                "subject" : user_data["subject"]
            })
        
        if "late_time" in user_data:
            classroom.update({
                "late_time" : user_data["late_time"]
            })
        
        if "admitted_students" in user_data:
            classroom.update({
                "admitted_students" : user_data["admitted_student"]
            })
        
        if "waiting_list" in user_data:
            classroom.update({
                "waiting_list" : user_data["waiting_list"]
            })
        
        if "current_class_id" in user_data:
            classroom.update({
                "current_class_id" : user_data["current_class_id"]
            })

        if "verification" in user_data:
            classroom.update({
                "verification" : user_data["verification"]
            })

        if "name" not in user_data and "subject" not in user_data and "admitted_students" not in user_data and "waiting_list" not in user_data and "verification" not in user_data and "subject" not in user_data: 
            return {
                "response": "You do not have any information to update"
            }, 300

        return {
            "response": "Information successfully updated"
        }, 200

    def verify_classroom(id):
        klase = ref.child(id)
        klase.child("verification").update({
            "verified":True
        })
        return "This classroom is verified."
    
    def delete_classroom(id):
        try:
            recycle = db.reference("/recycle/classrooms")
            all_users = dict(ref.child(id).get())
            ref.child(id).delete()
            recycle.push(all_users)
        except:
            pass
        return {
                "response": "Information deleted"
            }, 200
    
    def delete_class(id):
        recycle = db.reference("/recycle/classes")
        all_users = ref.child(id).get()
        
        recycle.push(all_users)

        print(all_users)
        ref.child(id).delete()
        return {
            "response": "Information deleted"
        }, 200
    
    async def check_past_duration():
        all_class = dict(ref.get())

        for i,e in all_class.items():
            if e["current_class_id"] == "No ID":
                continue
            current = class_ref.child(e["current_class_id"])
            current_class_starthour = int(e["verification"]["start"][0:2])
            current_class_duration = int(e['verification']['duration'])
            current_class_endhour = current_class_starthour + current_class_duration

            hour_now = datetime.datetime.now().hour

            if current_class_endhour < hour_now:
                current.update({
                    "status": "Finished"
                })
        
        print("Update")

    def present_student(data):
        klase = class_ref.child(data["class_id"])

        all_present = dict(klase.child("presents").get())
        all_late = dict(klase.child("lates").get())
        all_attendees = list(klase.child("students").get())

        found = False
        for i in all_attendees:
            if i["fullName"] == "none":
                continue

            if i["fullName"] == data["name"] and i["id"] == data["student_no"]:
                found = True 
                break
        
        if not found:
            return data["name"] + " is not on the list yet when this class is created."

        if data["name"] in all_present.keys():
            return data["name"]+" is already "+ klase.child("presents").child(data["name"]).child("status").get() +"."

        if data["name"] in all_late.keys():
            return data["name"]+" is already "+ klase.child("lates").child(data["name"]).child("status").get() +"."

        if data["status"] == "present":
            students = klase.child("presents").child(data["name"])
            students.set(data)
            estudyante = db.reference("/accounts/users/").child(data["student_no"])
            presentNiStudent = int(estudyante.child("presents").get())
            history = list(estudyante.child("history").get())
            print(presentNiStudent, " present noya")
            t = time.localtime()
            current_time = time.strftime("%D %H:%M", t)
            history.append({
                "date": current_time,
                "info": "You entered the class on time."
            })
            presentNiStudent+= 1
            print(presentNiStudent, " present noya")
            estudyante.update({
                "presents":presentNiStudent,
                "history":history
            })
            print(presentNiStudent, " naupdate")
            return data["name"]+" is present."
    
        if data["status"] == "late":
            students = klase.child("lates").child(data["name"])
            students.set(data)
            estudyante = db.reference("/accounts/users/").child(data["student_no"])
            lateNiStudent = int(estudyante.child("lates").get())
            lateNiStudent += 1
            history = list(estudyante.child("history").get())

            t = time.localtime()
            current_time = time.strftime("%D %H:%M", t)
            history.append({
                "date": current_time,
                "info": "You entered the class late."
            })
            estudyante.update({
                "lates":lateNiStudent,
                "history":history
            })
            return "The student is late."

    def absent_students(class_id):

        klase = class_ref.child(class_id)
        mga_absent = klase.child("absents")

        all_present = dict(klase.child("presents").get())
        all_late = dict(klase.child("lates").get())
        all_attendees = list(klase.child("students").get())

        for i in all_attendees:

            if i["fullName"] not in all_present and i["fullName"] not in all_late: 
                print(i["fullName"] + "- student")
                yung_absent = mga_absent.child(i["fullName"])
                yung_absent.set({
                    "fullName": i["fullName"],
                    "year_section":i["year_section"],
                    "status":"Absent",
                    "id":i["id"]
                })
                estudyante = db.reference("/accounts/users/").child(i["id"])
                absentNiStudent = int(estudyante.child("absents").get())
                absentNiStudent += 1
                history = list(estudyante.child("history").get())

                t = time.localtime()
                current_time = time.strftime("%D %H:%M", t)
                history.append({
                    "date": current_time,
                    "info": "You missed the class."
                })
                estudyante.update({
                    "absents":absentNiStudent,
                    "history":history
                })