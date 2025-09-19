import random
num = random.randint(0,100)
print("Lets play a little game")
diff = str(input("Choose your difficulty (Easy,Medium,Hard): "))
def mediummode():
    userguess = int(input("Guess a number from 1 to 100:"))
    attemptsremaining = 7
    while attemptsremaining > 0:
        if(userguess == num):
            attempts = 7-attemptsremaining
            print(f"Correct. you got it in {attempts} tries.")
            break
        elif(userguess> num):
            print(f"Incorrect, Too high. Try again. You have {attemptsremaining} tries.")
            attemptsremaining-=1
            userguess = int(input(":"))
        elif(userguess<num):
            print(f"Incorrect, Too low. Try again. You have {attemptsremaining} tries.")
            attemptsremaining-=1
            userguess = int(input(":"))

def easymode():
    userguess = int(input("Guess a number from 1 to 100:"))
    attemptsremaining = 10
    while attemptsremaining > 0:
        if(userguess == num):
            attempts = 10-attemptsremaining
            print(f"Correct. you got it in {attempts} tries.")
            break
        elif(userguess> num):
            print(f"Incorrect, Too high. Try again. You have {attemptsremaining} tries.")
            attemptsremaining-=1
            userguess = int(input(":"))
        elif(userguess<num):
            print(f"Incorrect, Too low. Try again. You have {attemptsremaining} tries.")
            attemptsremaining-=1
            userguess = int(input(":"))

def hardmode():
    userguess = int(input("Guess a number from 1 to 100:"))
    attemptsremaining = 5
    while attemptsremaining > 0:
        if(userguess == num):
            attempts = 5-attemptsremaining
            print(f"Correct. you got it in {attempts} tries.")
            break
        elif(userguess> num):
            print(f"Incorrect, Too high. Try again. You have {attemptsremaining} tries.")
            attemptsremaining-=1
            userguess = int(input(":"))
        elif(userguess<num):
            print(f"Incorrect, Too low. Try again. You have {attemptsremaining} tries.")
            attemptsremaining-=1
            userguess = int(input(":"))



if(diff.lower() == "easy"):
    easymode()
elif(diff.lower() == "medium"):
    mediummode()
elif(diff.lower() == "hard"):
    hardmode()

## shit can be cleaner but im learning