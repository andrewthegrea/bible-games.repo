import random

input_number = input("input a number ")

if input_number.isdigit():
    input_number = int(input_number)

    if input_number <= 0:
        print("Type a number greater than 0 next time.")
        quit()
else:
    print("type a number.")
    quit()

random_number = random.randint(1, input_number) 
guesses = 0

while True:
    guesses += 1
    user_guess = input("Make a guess: ")

    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print("type a number next time.")
        continue

    if user_guess == random_number:
        print("You got it!")
        break
    elif user_guess < random_number:
        print("Too low.")
    elif user_guess > random_number:
        print("Too high.")
    else:
        print("Too high.")

print("You got it in {guesses} guesses.")
