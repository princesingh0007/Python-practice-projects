# import random


from random import random


options=("rock","paper","scissors")

playing = True

score=0
lose=0

while playing:
    player=None
    computer = random.choice(options)


    while player not in options:
        player = input("enter a choice b/w (rock ,papper, scissors): ")


        print(f"Player:{player}")
        print(f"computer:{computer}")

    for player in options:
        
        if player == computer :
            print("it was an tie")
        elif player == "paper" and computer == "rock" :
           print("you are the winner")
           score+=1
        elif player == "scissors" and computer == "paper" :
            print("you are the winner")
            score+=1
        elif player == "rock" and computer == "scissors" :
            print("you are the winner")
            score+=1
        else :
            print("you lose!")
            lose+=1
            
    print(f"your score {score} and your {lose}")
        


