import random
import turtle

window = turtle.Screen()
window.title("Retro RPG Combat Simulator")
window.bgcolor("black")
window.setup(width=600, height=400)


def reset_game():
    global game
    game = {
        "player_hp": 100,
        "monster_hp": 100,
        "player_mana": 50,
        "messages": [],
    }


drawer = turtle.Turtle()
drawer.hideturtle()
drawer.speed(0)
drawer.color("white")


def draw_interface():
    drawer.clear()

    drawer.penup()
    drawer.goto(-200, 100)
    drawer.write(
        f"Hero HP: {game['player_hp']}\nMana: {game['player_mana']}",
        font=("Arial", 16, "bold"),
    )

    drawer.goto(100, 100)
    drawer.write(f"Orc HP: {game['monster_hp']}", font=("Arial", 16, "bold"))

    show_messages = game["messages"][-3:]
    drawer.goto(-200, 0)
    messages_combined = "\n".join(show_messages)
    drawer.write(messages_combined, font=("Arial", 16, "bold"))

    if game["monster_hp"] <= 0:
        drawer.goto(-150, -50)
        drawer.write("VICTORY! THE ORC IS DEFEATED!", font=("Arial", 18, "bold"))
    elif game["player_hp"] <= 0:
        drawer.goto(-150, -50)
        drawer.write("GAME OVER... YOU DIED.", font=("Arial", 18, "bold"))


def player_attack():
    if game["player_hp"] <= 0 or game["monster_hp"] <= 0:
        return

    damage = random.randint(10, 20)
    crit_roll = random.randint(1, 100)

    if crit_roll <= 20:
        damage = damage * 2
        game["messages"].append(f"💥 CRITICAL HIT! You dealt {damage} damage! 💥")
    else:
        game["messages"].append(f"You dealt {damage} damage!")

    game["monster_hp"] -= damage
    game["monster_hp"] = max(game["monster_hp"], 0)

    draw_interface()

    if game["monster_hp"] > 0:
        monster_attack()


def monster_attack():
    game["player_mana"] += 5
    game["player_mana"] = min(game["player_mana"], 50)

    damage = random.randint(5, 15)
    game["player_hp"] -= damage
    game["player_hp"] = max(game["player_hp"], 0)
    game["messages"].append(f"The orc dealt {damage} damage!")

    draw_interface()


def heal():
    if game["player_hp"] <= 0 or game["monster_hp"] <= 0:
        return

    if game["player_mana"] < 15:
        game["messages"].append("Not enough mana to cast a healing spell!")
        draw_interface()
        return

    game["player_mana"] -= 15
    heal_amount = random.randint(15, 25)
    game["player_hp"] += heal_amount

    game["player_hp"] = min(game["player_hp"], 100)

    game["messages"].append(f"You cast a spell and healed for {heal_amount} HP!")
    draw_interface()
    monster_attack()


def reset():
    if game["monster_hp"] <= 0 or game["player_hp"] <= 0:
        reset_game()
        draw_interface()


reset_game()
draw_interface()

window.listen()
window.onkey(player_attack, "space")
window.onkey(heal, "h")
window.onkey(reset, "r")

window.mainloop()
