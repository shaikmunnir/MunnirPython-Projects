import random
total=0
while True:
      Dice=input("Enter YES for roll the dice,NO for exit the game: ").lower()
      if Dice=="yes":
          dice1=random.randint(1,6)
          dice2=random.randint(1,6)
          total+=1
          print(f"{dice1},{dice2} NO.of times dice rolled: {total}")
      elif Dice=="no":
          print("Exit,GO OVER!!!")
          break
      else:
           print("INVALID CHOICE!!")   






