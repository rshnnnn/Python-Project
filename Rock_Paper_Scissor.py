print("Welcome to Rock Paper and Scissor Game")# Printing game name 
import random # import computer random number 

print("1 =Rock")
print("2 =Paper")
print("3 =Scissor")

# Information display
def rock_paper_scissor():
    print()

computer=random.randint(1,3) # Computer random choice 

#Taking input from user 
choices = {1: "Rock", 2: "Paper", 3: "Scissors"}

you=(int(input("Enter your choice= 1/2/3: ")))

# Choice selection
if you not in choices:
    print("Invalid choice please try again! ")

else:
    print("You choose: ",you)
    
    print(f"\nComputer chose: {choices[computer]}")

# Draw condition
if(computer==you):
    print('Draw, Try again')
# Game condition 
elif (computer == 1 and you == 2) or \
         (computer == 2 and you == 3) or \
         (computer == 3 and you == 1):
        print("✅ You Win!")
# Losing condition 
else:
     print("You Lose! ")



rock_paper_scissor()
    