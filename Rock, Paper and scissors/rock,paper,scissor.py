import random  

moves=["rock","paper","scissor"]
comp_points=0
player_points=0
print("WELCOME TO ROCK, PAPER, SCISSORS! THERE ARE 5 ROUNDS!!!")

for i in range(1,6):
    print("ROUND",i)
    choice=random.randint(0,2)
    p=input("choose rock, paper or scissor: ")
    c=moves[choice]

    if(p==c):
        print("Both chose",p,", so it is a draw!")
    else:
        print("Computer chose",c,end=". ")
        if p=="rock" and c=="paper":
            print("Paper beats rock\nComputer gets a point.")
            comp_points+=1
        elif p=="rock" and c=="scissor":
            print("Rock beats scissor!\nPlayer gets a point.")
            player_points+=1
        elif p=="paper" and c=="rock":
            print("Paper beats rock!\nPlayer gets a point.")
            player_points+=1
        elif p=="paper" and c=="scissor":
            print("Scissor beats paper!\nComputer gets a point.")
            comp_points+=1
        elif p=="scissor" and c=="rock":
            print("Paper beats rock!\nPlayer gets a point.")
            player_points+=1
        elif p=="scissor" and c=="paper":
            print("Scissor beats paper!\nComputer gets a point.")
            comp_points+=1

print("Computer = ",comp_points,"   Player = ",player_points)
if comp_points==player_points:
    print("Draw")
elif comp_points>player_points:
    print("Computer won with",comp_points,"points")
else:
    print("player won with",player_points,"points")



    
