import random #importing the random module
playing = True #initialize
number = str(random.randint(10,20))#random number between 10 and 20
print("I will generate a number from 10 to 20, and you have to guess the number one digit at a time")
print("the game ends when you get 1 hero")
#iterate loop till the condition is true
while playing:
  guess = input("Give me your best guess:")#iterate loop till the condition true
  if number == guess:
    print("you guessed the number correctly!")
    print("the number was", number)
    break
  else:
    print("Your guess isn't quite right, try again!")