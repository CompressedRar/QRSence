from flask import *
from FireBaseImage.FirebaseConfig import *
from FireBaseImage.ProfileManager import ProfileManager as profile
import random
from datetime import *
import time
ref = db.reference("/sessions/active")


"""
session_id = {
    "session_id":"kjhasdfadf",
    "title" : "IF Statements",
    "year_section" : "BSCS-3B",
    "description" : "test description",
    "subject" : "PL101",
    "additional_details": {
        "created_by" : "user",
        "start" : "8:00PM",
        "end" : "9:00PM"
    }
    "attendees": {
        "Jiovanni M. Pareja": {
            "time_of_entry": "8:01PM",
            "status": "present"
        }
    }
}

"""
class SessionDB:
        
    def get_all_sessions():
        all_sessions = ref.get()
        return jsonify(all_sessions)


    def get_active_sessions():

        all_users = ref.get()
        print(all_users)
        return json.dumps(all_users)

    def get_active_session_by_id(id):

        all_users = ref.child(id).get()
        return json.dumps(all_users)

    def add_session(id, session_data):
        
        find_user = ref.child(id).get()
        if find_user :
            return {
                "response": "ID already taken"
            }, 400
        
        if "title" not in session_data or "year_section" not in session_data or "description" not in session_data or "subject" not in session_data :
            return {
                "response": "Incomplete request data."
            }, 300
        
        #add student
        users = db.reference("/accounts/").child("users").get()
        all_attendees = {}

        for i,e in dict(users).items(): 
            if e["year_section"] == session_data["year_section"].replace('-',''):
                all_attendees[e["fullName"]] = {
                    "time_of_entry":"0:00PM",
                    "status": "None"
                }
        if len(all_attendees) == 0:
            all_attendees = {
                "dummy":{
                    "time_of_entry": "12:22PM",
                    "status":"present"
                }
            }
        current_date_formatted = datetime.now().strftime("%d-%m-%Y")

        all_users = ref.child(id)
        all_users.set({
            "session_id": id,
            "title" : session_data["title"],
            "year_section" : session_data["year_section"].replace('-',''),
            "description" : session_data["description"],
            "subject" : session_data["subject"],
            "status" : "Ongoing",
            "date": current_date_formatted,
            "additional_details": {
                "created_by" : session_data["creator"],
                "start" : session_data["start"],
                "end" : session_data["end"]
            },
            "attendees": all_attendees
        })

        return {
            "response": "Session successfully created."
        }, 200

    def end_session(id):
        find_user = ref.child(id)
        if not find_user:
            return json.dumps({
                "response": "Session cannot be found."
            }), 400
        
        find_user.update({
            "status" : "Finished"
        })

        return {
            "response": "Session successfully ended."
        }, 200


    def present_student(id, data):
        session = ref.child(id).child("attendees")
        t = time.localtime()
        current_time = time.strftime("%H:%M", t)

        print(data["name"].replace(".",""), current_time)
        session.update({
            data["name"].replace(".","") :{
                "status": "Present",
                "time_of_entry": current_time
            }
        })

        return "success"
    
    

