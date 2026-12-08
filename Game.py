import random
print("==*==*=UBAID'S GAME=*==*==")
game_coin = 10000
print("total game coin: ", game_coin)
option = [1,2,3,4,5]
print(option)
comp_coin = 0
plyr_coin = 0
while game_coin > 0:
  comp = random.choice(option)
  try:
    you = int(input("enter your choice: "))
  except ValueError:
    print("please enter a number")
    continue
  if you not in option:
    print("invalid choice! try again")
    continue
  if comp == you:
    plyr_coin += 1000
    game_coin -= 1000
    print("you win!(+1000)")
  else:
    comp_coin += 1000
    game_coin -= 1000
    print(f"you loose! computer chose: {comp}, +1000 for comp")
print("==*==*=GAME OVER=*==*==")
print("player coin: ", plyr_coin)
print("comp coin: ", comp_coin)
if plyr_coin > comp_coin:
  print(" congratulations🎉")
  print("you win!")
  print("your total coin: ", plyr_coin)
elif comp_coin > plyr_coin:
  print("comp win!")
  print("comp total coin: ", comp_coin)
else:
  print("match tie")
        
  
    
    