""""
WORKFLOW OF PROJECT 
1- input from user(Rock , paper,Scissor)
2-Computer Choice (Computer will choose randomly not conditionally)
3-Result print

Cases:
A-Rock
Rock-Rock=tie
Rock-paper=Pper win
Rock-scissor=Rock win

B-Paper
paper-paper=tie
paper-rock=paper win
paper-scissor=scissor win

C-Scissor
scissor-scissor=tie
scissor-rock=paper win
scisssor-paper=paper win



"""

import random
item_list=["Rock","Paper","Scissor"]

while True:
    User_choice=input("Enter your move:Rock,Paper,Scissor=").capitalize()

    if User_choice not in item_list:
        print("Invalid choice! Please choose Rock, Paper, or Scissor.")
        continue

    comp_choice=random.choice(item_list)

    print(f"Your choice={User_choice},Computer choice= {comp_choice}")

    if User_choice == comp_choice:
        print("Both chooses same : Match tie")

    elif (User_choice=="Rock"):
        if comp_choice=="Paper":
            print("Paper beats rock,Computer win")

        else:
            print("Rock beats scissor , You win")

    elif( User_choice=="Paper"):
        if comp_choice=="Scissor":
            print("Scissor beats paper, Computer win")

        else:
            print("Paper beats rock,You win")

    elif(User_choice=="Scissor"):
        if comp_choice=="Paper":
            print("Scissor beats paper,You win")

        else:
            print("Rock beats scissor,Computer win")

    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        break
    