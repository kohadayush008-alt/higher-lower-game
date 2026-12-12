from art import logo
from art import vs
import random
from game_data import data

#defining game repetion
game_end=False


#defining initial score
score=0

# Diplay art
print(logo)

# generate random account from the game data
def random_account():
    return random.choice(data)

#store the random generated data in variable
a=random_account()
b=random_account()
while a == b:
    b = random_account()


#printable format
def print_format(letter,x):
    print(f"Compare {letter.upper()}:", x["name"], ",", x["description"], ",", "from", x["country"])


print_format("a",a)
print(vs)
print_format("b",b)

#ask a user for a guess
guess = input("Who has more followers? Type 'A' or 'B': ").upper()

#checking answer is correct or not and feedback on their guess and score keeping
def answer(guess):
    global score
    global game_end
    if guess == "A" and a["follower_count"]>b["follower_count"]:
        score += 1
        print(f"You are right! current score:{score} ")
        game_end = False
    elif guess == "B" and b["follower_count"]>a["follower_count"]:
        score += 1
        print(f"You are right! current score:{score} ")
        game_end = False
    else:
        print(f"Sorry that's wrong. Final score:{score} ")
        game_end = True


answer(guess)

# making game repetable and matching account at positon b become at a in next round
while not  game_end:
    a=b
    b=random_account()
    while a==b:
        b=random_account()
    print_format("a",a)
    print(vs)
    print_format("b",b)

    guess = input("Who has more followers? Type 'A' or 'B': ").upper()
    answer(guess)
