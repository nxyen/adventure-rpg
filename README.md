# Retro RPG Combat Simulator

A small turn-based battle game made with Python's `turtle` module. You face an orc: attack, heal, and try to survive.

## Controls

| Key | Action |
|---|---|
| Space | Attack |
| H | Heal (costs 15 mana) |
| R | Play again (after you win or lose) |

## Features

- 20% chance of a critical hit (double damage)
- The orc hits back after every move
- Mana refills by 5 each turn (max 50)
- A battle log in the window shows the last 3 messages
- HP never goes below 0, and healing caps at 100

## How to run

You need Python 3. `turtle` comes with Python, so there's nothing to install.

```
python adventure-rpg.py
```

## What I learned

- When `global` is needed: to replace a variable, but not to change what's inside a list or dictionary
- References vs copies: `=` doesn't copy, so my "default" dictionary was secretly sharing its messages list with the game
- Keeping the drawing code separate from the game logic
- Using `min()` and `max()` as a ceiling and a floor
- Storing the whole game state in one dictionary

## Notes

The first version was written with help from AI. I then went through every line until I understood it, and made the fixes and new features myself: the battle log, mana refill, restart key, HP floor and moving everything into one game dictionary.
