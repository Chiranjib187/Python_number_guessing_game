import random

number = random.randint(1, 20)
print(" I am thinking of a number between 1-20")

for i in range(1,3):
    print("take the guess")
    guess = int(input("Enter your guess: "))
    if guess<number:
        print("Your guess is too low")
    elif guess>number:
        print("your guess is too high")
    else:
        break

if guess == number:
    print("Good job! you guessed my number in " + str(i) + " guesses")
else:
    print("Nope. The number I was thinking of was " + str(number))