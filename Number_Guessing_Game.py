import random
print("Welcome the Number Guessing")
print("Rules: ")
print("1) You must guess the number before the attempts are finished ")

number_mq=random.randint(1, 100)

attemps=0
while attemps == 0:
    difficulty = int(input("Select the difficulty: 1 easy, 2 medium, 3 hard: "))
    if difficulty == 1:
        attemps = 15
    elif difficulty == 2:
        attemps = 10
    elif difficulty == 3:
        attemps = 5
    else:
        print("The difficulty is invalid. Try again.")

attemps_in_game=0
found=False

while attemps!=0:
    number_in_game=int(input("Enter the number"))
    if number_in_game==number_mq:
        found=True
        attemps_in_game+=1
        break
    elif number_in_game<number_mq:
        print("The number is major")
        attemps_in_game+=1
        attemps-=1
    elif number_in_game>number_mq:
            print("The number is minor")
            attemps_in_game+=1
            attemps-=1

if found:
    print(f"Congratulations you found the number and did it in {attemps_in_game} attempts")
else:
    print("You lost")