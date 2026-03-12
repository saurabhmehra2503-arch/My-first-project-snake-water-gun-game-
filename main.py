# Rock, paper, scissor game

import random

# created variable of each
'''
rock = 1
paper = 2
scissor = 3
'''
# First we will code to take a choice from computer and user.
n = 0

while 1 > n:
    computer = random.choice([1, 2, 3]) #Computer will chose random choice by importing random module 
    yourchoice = input("enter your choice: ")

    # yourdict is for the user choice and the choice will be converted as r, p, s 
    yourdict = { 'r':1, "p": 2, "s":3}

    # reversedict created beacuse to show in the output what choices have been made by user and computer
    reversedict = { 1: "rock", 2:"paper", 3:"scissor"}

    you = yourdict[yourchoice]

    print(f"computer choose {reversedict[computer]} and you choose {reversedict[you]}")

    if computer == you:
        print("its a draw")

    else:
        if (computer == 1 and you == 2):
            print("You lose!")
        
        elif (computer == 1 and you == 3):
            print("Congratulation, you win!")
        
        elif (computer == 2 and you == 1):
            print("Your lose!")
        
        elif (computer == 2 and you == 3):
            print("congratualtion, you win!")

        elif (computer == 3 and you == 1):
            print("congratulation, you win!")
        
        elif (computer == 3 and you == 2):
            print("you lose!")