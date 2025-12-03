import random
from random import choice

goal_player = 0
goal_comp = 0
choices = ["камень","ножницы","бумага"]
while goal_player < 3 and goal_comp <3:
    player_choice = input("Ваш выбор (камень, ножницы, бумага): ").lower()
    comp_choice = random.choice(choices)
    print(f"Компьютер выбрал: {comp_choice}")

    if player_choice == comp_choice:
        print("Ничья!")
    elif (player_choice == "камень" and comp_choice == "ножницы") or \
            (player_choice == "ножницы" and comp_choice == "бумага") or \
            (player_choice == "бумага" and comp_choice == "камень"):
        print("Вы выиграли этот раунд!")
        goal_player += 1
    else:
        print("Компьютер выиграл этот раунд!")
        goal_comp += 1

    print(f"Счёт: Игрок {goal_player} - Компьютер {goal_comp}\n")