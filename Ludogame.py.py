import random


print ("My first ludu game using python")

# import random
print ("SIMPLE LUDO GAME")

player1 = 0 
player2 = 0
player3 = 0
player4 = 0


while player1 < 10:
  input("Player 1 press enter to roll the dice")

  dice = random.randint(1, 6)

  print("Player 1 rolled:", dice)

  player1 += dice
  print("Player 1 position:", player1)


while player2 < 10:
  input ("player 2 press enter to roll the dice")

  dice = random.randint(1, 6)

  print ("player2 rolled:, dice")

  player2 += dice
  print("player 2 position:, player2")


