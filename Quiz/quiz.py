import sys

points=0

q1={
    "prompt":"1. Which city is home to the Brandenburg Gate?",
    "option":['Vienna','Zurich','Berlin'],
    "key":"berlin",
    "op":"c"
    }
q2={
    "prompt":"2. Which app has the most total users?",
    "option":['Tiktok','Instagram','Facebook'],
    "key":"instagram",
    "op":"b"
    }
q3={
    "prompt":"3. What city hosted the 2002 Olympic Games?",
    "option": ['Tokyo','Beijing','Sydney'],
    "key":"sydney",
    "op":"c"
}
q4={
    "prompt":"4. Which of the following was considered one of the Seven Ancient Wonders?",
    "option": ['Colossus of Rhodes','Colosseum','Great wall of China'],
    "key":"colossus of rhodes",
    "op":"a" 
}
q5={
    "prompt":"5. Which animal has the highest blood pressure?",
    "option":['Giraffe','Cheetah','Hippopotamus'],
    "key":"giraffe",
    "op":"a"
}

questions=list()
questions.append(q1)
questions.append(q2)
questions.append(q3)
questions.append(q4)
questions.append(q5)

print("Hello to the computer quiz!!! :>")

if input("Do you want to play?")=='no':  #asking user if they wanna play
     sys.exit()

print("Let's start the quiz!")

for q in questions:
    print(q.get("prompt"))
    print("A.",q.get("option")[0]," B.",q.get("option")[1]," C.",q.get("option")[2])

    choice=input("Enter the correct option:")

    if choice.lower()==q.get("key") or choice.lower()==q.get("op"):
       print("You chose the correct answer!!!")
       points+=1
    else:
       print("You chose The wrong answer is",q.get("key"))

print("\n_______________________________________\nYour Score is",points,"/ 5")


 






        
