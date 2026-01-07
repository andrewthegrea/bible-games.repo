import random
score = 0

while True:
    start_game = input("do you want to play bible quize? yes/no: ").lower()
    if start_game == "yes":
        break
    elif start_game == "no":
        print("okey bye")
        quit()
    else:
        print("please answer with yes or no")
user_name = input("what's your name? ",)
print(user_name," you are welcom to bible quize game!!")

Question1 = input("who is referd as jesus earthly father? ").lower()

if Question1 == "joseph":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is joseph")
    print("you score ", score, "over 10")

Question2 = input("how old is Methuselah? ").lower()

if Question2 == "969 years":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is 969 years")
    print("you score ", score, "over 10")
Question3 = input("Who was the first man created by God? ").lower()

if Question3 == "adam":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is Adam")
    print("you score ", score, "over 10")
Question4 = input("Who built a large ark to survive the Great Flood? ").lower()

if Question4 == "noah":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is Noah")
    print("you score ", score, "over 10")

Question5 = input("What was the name of the giant defeated by David with a sling and a stone? ").lower()

if Question5 == "goliath":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is Goliath")
    print("you score ", score, "over 10")

Question6 = input("Who was known as the wisest man in the world and built the temple in Jerusalem? ").lower()

if Question6 == "solomon":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is Solomon")
    print("you score ", score, "over 10")

Question7 = input("Which prophet was swallowed by a great fish (often called a whale) for three days? ").lower()

if Question7 == "jonah":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is Jonah")
    print("you score ", score, "over 10")

Question8 = input(" In what city was Jesus born? ").lower()

if Question8 == "bethlehem":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is Bethlehem")
    print("you score ", score, "over 10")
Question9 = input("What was Jesus's first recorded miracle? ").lower()

if Question9 == "turning water into wine":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is turning water into wine")
    print("you score ", score, "over 10")

Question10 = input("How many disciples did Jesus choose to be his closest followers? ").lower()

if Question10 == "12":
    print("correct")
    score += 1
    print("you score ", score, "over 10")
else:
    print("incorrect")
    print("the correct answer is 12")
    print("you score ", score, "over 10")