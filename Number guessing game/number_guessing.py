import random

class randomNumber:
    best=0
    def __init__(self):
        self.num=random.randint(1,100)

    def guess(self):
        found=0
        num_guess=0
        while found==0:
            g=int(input("Enter your guess: "))
            if g>self.num:
                print("Go lower")
            elif g<self.num:
                print("Go higher")
            else:
                print("You found the number!!! It is",g,".")
                found+=1
            num_guess+=1
        return num_guess

    @classmethod
    def bestScore(cls,score):
        if cls.best==0 or score < cls.best:
            cls.best = score
     
 
while (input("Do you wanna play the number guessing game?\n1. Yes   2. No\n")).strip().lower() not in ('no','nope','nah','2'):
    p=randomNumber()
    score=p.guess()
    print("Number of guess =",score)
    p.bestScore(score)
    print("------------------------")

print("Best score =",randomNumber.best)
