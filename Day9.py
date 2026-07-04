#stone paper scissors 
import random
comp_score=0
user_score=0
while True:
    print(f"current score of you is {user_score} and computer is {comp_score}")
    user_input=int(input("Enter 1 for rock, 2 for paper, 3 for scissors : "))
    computer_iput=random.randint(1,3)

    if user_input==1 and computer_iput==3:
        print("You win\n")
        user_score+=1
    elif user_input==2 and computer_iput==1:
        print("You win\n")
        user_score+=1
    elif user_input==3 and computer_iput==2:
        print("You win\n")
        user_score+=1
    elif user_input==computer_iput:
        print("It is a draw\n")
    else:
        print("Computer wins!\n")
        comp_score+=1
    if comp_score==6:
        print("Computer has won the game!")
        break
    elif user_score==6:
        print("You have won the game!")
        break

#stone paper scissors 
import random 
comp_score=0
user_score=0
while True :
    print(f"current scores of you is {user_score} and your opponent score is {comp_score}")
    user=int(input("1 for stone , 2 for paper and 3 for scissors . choose from it : "))
    com=random.randint(1,3)
    if user==1 and com==3 :
        user_score+=1
        print("you won the round ")
    elif user==2 and com==1:
        user_score+=1
        print("you won the round ")
    elif user==3 and com==2:
        user_score+=1
        print("you won the round ")
    elif user==com:
        print("it was draw")
    else :
        comp_score+=1
        print("computer won this round ")
    if user_score==5:
        print("computer won this round ")
        break
    elif comp_score==5:
        print("congratulations you won this game ")
        break



