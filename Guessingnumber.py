import random
number=random.randint(1,100)
while True:
    try:
        guess=int(input("Enter your number: "))

        if guess<number:
            print("Too Low!!!")
        elif guess>number:
            print("Too High!!!")
        elif guess==number:
            print("Congratulation! You guessed the Number.")
            break
    except ValueError:
        print("Please enter a valid number!!!")