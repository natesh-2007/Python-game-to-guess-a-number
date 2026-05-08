import random

name = str(input("Enter your name: "))

print(
    f"Hii {name}, welcome to our exciting game.\n"
    "In this game, you will get 3 chances to guess a number from 1 to 10.\n"
    "Are you ready to play this game?"
)

number = random.randint(1, 10)

conformation = int(input("1 - Yes\n2 - No\n"))

if conformation == 1:

    for i in ['First chance: ', 'Second chance: ', 'Third chance: ']:

        a = int(input(i))

        if a == number:
            print(
                f'Congratulations {name}, you won this game. '
                'Have a nice day ahead!'
            )
            break

        else:
            print("Try again")

    else:
        print(f'Sorry {name}, you lost this game.')

else:
    print("Okay! Maybe next time.")