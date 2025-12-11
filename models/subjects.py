from flask import *
from FireBaseImage.FirebaseConfig import *
from FireBaseImage.ProfileManager import ProfileManager as profile
import random
from datetime import *
import time
ref = db.reference("/subjects")


"""
subject = {
    "subject":"Programming Languages",
    "code" : "PL101",
    "department" : "BSCS-3B",
    "teachers" : [ids]
    
}

"""
class SubjectDB:
        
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

    def add_subject(id, subject_data):
        
        find_user = ref.child(id).get()
        if find_user :
            return {
                "response": "ID already taken"
            }, 400
        

        if "subject" not in subject_data or "code" not in subject_data or "department" not in subject_data:
            return {
                "response": "Incomplete request data."
            }, 300
        
        teacherref = db.reference("/accounts/teachers")
        teachers = teacherref.get()
        newteachers = {}
        for i, e in teachers.items():
            print(i)

            if i in subject_data['teachers']:
                newteachers[i] = e
                updatesub = list(teacherref.child(i).child("subjects").get())
                updatesub.append(subject_data['subject'])
                teacherref.child(i).child("subjects").set(updatesub)

        
        newsub = ref.child(id)

        newsub.set({
            "subject":subject_data['subject'],
            "code":subject_data['code'],
            "department":subject_data['department'],
            "teachers": newteachers
        })
        
        return {
            "response": "Subject successfully created."
        }, 200

    def end_session(id):
        find_user = ref.child(id)
        if not find_user:
            return json.dumps({
                "response": "User cannot be found."
            }), 400
        
        find_user.update({
            "status" : "Finished"
        })

        return {
            "response": "Session successfully ended."
        }, 200

    def delete_subject(id):
        try:
            recycle = db.reference("/recycle/subjects")
            all_users = dict(ref.child(id).get())
            ref.child(id).delete()
            recycle.push(all_users)
        except:
            pass
        return {
                "response": "Information deleted."
            }, 200


    
    

