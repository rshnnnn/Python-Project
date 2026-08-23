# Guess a number game 
print("Welcome to the Guess Number Game !!")

# Computer is choosing one random number 
import random
computerGuessedNumber=random.randint(1,100)


# Taking user input number for comparision 
userGuessNumber=int(input("Enter your number: "))

# If both number are same 
while True:
    userGuessNumber = int(input("Enter your number: "))

    if computerGuessedNumber == userGuessNumber:
        print(f"You guessed it right! You won 🎉")
        print(f"Your choice: {userGuessNumber}, Actual number: {computerGuessedNumber}")
        break

    elif computerGuessedNumber > userGuessNumber:
        print("Your number is too low, guess a higher number ⬆️")

    else:
        print("Your number is too high, guess a lower number ⬇️")