from openpyxl import *
from FireBaseImage.FirebaseConfig import *
from FireBaseImage.ProfileManager import ProfileManager as profile
import randomID
from datetime import date
all_classes = db.reference("/classes")

"""filename = "testexcelpython1.xlsx"
wb = load_workbook(filename="./excels/testexcelpython.xlsx")
sheet = wb.active

sheet["A1"] = "hello"
sheet["A2"] = "hehe"

wb.save(filename="./excels/"+filename)"""

def get_classroom_report(classroom, term, teacher,department,timesched,classroomname):
    dict_classes = dict(all_classes.get())
    all_students = []


    for i, e in dict_classes.items():
        if e["classroom_id"] != classroom or e["term"] != term:
            continue

        for h,j in e["absents"].items():
            if h == "none":
                continue
            else:
                all_students.append(h)
        
        for h,j in e["lates"].items():
            if h == "none":
                continue
            else:
                all_students.append(h)
        
        for h,j in e["presents"].items():
            if h == "none":
                continue
            else:
                all_students.append(h)
    
    all_names = set(all_students)
    all_names_with_stats = {}

    for j in all_names:
        all_names_with_stats[str(j)] = {
            "lates":0,
            "presents":0,
            "absents":0
        }

    for name, stat in all_names_with_stats.items():
        for klase, state in dict_classes.items():

            if state["classroom_id"] != classroom or state["term"] != term:
                continue

            if name in dict(state["absents"]).keys():
                all_names_with_stats[name]["absents"] += 1
                print(klase, "absents", name)
            
            if name in dict(state["lates"]).keys():
                all_names_with_stats[name]["lates"] += 1
                print(klase, "lates", name)

            if name in dict(state["presents"]).keys():
                all_names_with_stats[name]["presents"] += 1
                print(klase, "presents", name)
    
    print(all_names_with_stats)

    filename = "[" + str(term)+"]" + str(classroomname) + str(randomID.generate()) +".xlsx"
    wb = load_workbook(filename="./excels/attendanceTemplate.xlsx")
    sheet = wb.active

    #A12 starting row 
    #E12 presents
    #F12 absents
    #G12 lates
    row = 12
    print("Department:", department)
    print("Classroom Name:", classroomname)
    print("Schedule:", timesched)
    print("Term:", term)
    print("Teacher:", teacher)
    sheet["A3"] = department
    sheet["A5"] = classroomname
    sheet["A7"] = timesched
    sheet["A8"] = term
    sheet["A9"] = teacher

    for names, stat in all_names_with_stats.items():
        sheet["A"+str(row)] = names
        sheet["E"+str(row)] = stat["presents"]
        sheet["F"+str(row)] = stat["absents"]
        sheet["G"+str(row)] = stat["lates"]
        row +=1



    wb.save(filename="./excels/"+filename)
    return profile.upload_Report(filename, "./excels/"+filename)

def getClassAttendance(classid, started, ended):
    yungKlase = dict(all_classes.child(classid).get())
    allStudents = {}

    for i, e  in dict(yungKlase["presents"]).items():
        if i == "none":
            continue

        allStudents[i] = e["status"] 
    
    for i, e  in dict(yungKlase["lates"]).items():
        if i == "none":
            continue

        allStudents[i] = e["status"] 

    for i, e  in dict(yungKlase["absents"]).items():
        if i == "none":
            continue

        allStudents[i] = e["status"] 

    classroom = dict(db.reference("/classrooms").child(yungKlase["classroom_id"]).get())

    sortedStudents = sorted(allStudents)
    filename = "[" + str(classroom["name"])+"] " + str(randomID.generate()) +".xlsx"
    wb = load_workbook(filename="./excels/attendanceTemplatePerClass.xlsx")
    sheet = wb.active

    #A12 starting row 
    #E12 presents
    #F12 absents
    #G12 lates
    row = 12
    sheet["A3"] = classroom["department"]
    sheet["A5"] = classroom["name"]
    sheet["A6"] = date.today()
    sheet["A7"] = started + " - " + ended
    sheet["A8"] = yungKlase["term"]
    sheet["A9"] = classroom["teacher"]

    for names in sortedStudents:
        sheet["A"+str(row)] = names
        sheet["E"+str(row)] = str(allStudents[names]).upper()
        row +=1

    wb.save(filename="./excels/"+filename)
    return profile.upload_Report(filename, "./excels/"+filename)
    

#res = getClassAttendance("CuIvPvIqIw","e","e","e","e")
#print(res)

#rees = get_classroom_report("KnJeYePwGr","PRELIM","Jerimy Lumibao","College of Computing Studies","2:00PM - 7:00PM", "PL101 BSCS3B")
#print(rees)




