from datetime import datetime
import json
import sys

class attendance_calc:
    periods_day=[7,6,7,7,7]
    total_perweek=[
                   (17*periods_day[0]),
                   (14*periods_day[1]),
                   (15*periods_day[2]),
                   (17*periods_day[3]),
                   (13*periods_day[4])
                    ]
    total=0

    def __init__(self,name,absent):
        self.name=name
        self.absent=absent

    @classmethod
    def total(cls):
        cls.total=sum(cls.total_perweek)

    @property
    def percentage(self):
        return ((self.total-self.absent)/self.total)*100

    def entire_day(self,day):
        if day.strip().lower()=="tuesday":
            self.absent+=6
        else:
            self.absent+=7

    def certain_periods(self,ab):
        self.absent+=ab


try:
    with open("attendance.json","r") as file:
        records=json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    records={}

attendance_calc.total()
names=set()
students=[]

n=input("Enter the name of student: ").strip().lower()
names.add(n)
i=0
flag=0

for name in names:
    if name in records:
        flag=1
        if len(students)==0:
            s=attendance_calc(name,records[name]["absent"])
            students.append(s)
        else:
            students[i].absent=records[name]["absent"]
        break
    else:
        i+=1

if flag==0:
    s=attendance_calc(n,0)
    students.append(s)

for s in students: 
    print("Calculating attendance for",s.name)
    while (input("Are you going planning to be absent? ")).strip().lower() not in('n','nah','no','hell no','nope','noe','nahhh'):
         date_str=input("Enter the date in dd-mm-yy format: ").strip()
         date_obj=datetime.strptime(date_str, "%d-%m-%y")

         choice=int(input("1. absent for entire day  2. absent for certain classes on that day: "))
         if choice==1:
            s.entire_day(date_obj.strftime("%A"))
         else:
            ab=int(input(f"Enter the number of periods you not attending on {date_str} {date_obj.strftime('%A')}: "))
            s.certain_periods(ab)

    print("Attendance of",s.name,"is",round(s.percentage, 2),"%")

    consent=input("Do you want to save the new percentage:")
    if consent.strip().lower() in ('n','nah','no','hell no','nope','noe','nahhh'):
        sys.exit()

    records[s.name] = {
    "absent": s.absent,
    "percentage": round(s.percentage, 2)
    }

    with open("attendance.json", "w") as file:
        json.dump(records, file, indent=4)
