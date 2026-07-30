"""
============================================================
THE 67 CHALLENGE — INSTALLATION GUIDE
============================================================

Requirements:
- Python 3.10 or newer

Installation:

1. Download or clone the project:

   git clone git@github.com:Chenboda01/My-First-Python-Code.git

2. Enter the project folder:

   cd My-First-Python-Code

3. Run the game:

   python app.py

   If that does not work, try:

   python3 app.py

No external Python packages are required.
============================================================
"""

import random
import time


# ============================================================
# PLAYER DATA
# ============================================================

player = {
    "name": "",
    "age": "",
    "health": 5,
    "xp": 0,
    "inventory": [],
    "achievements": [],
}


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def pause():
    input("\nPress Enter to continue...")


def show_title():
    print(
        r"""
============================================================
                     THE 67 CHALLENGE
============================================================
"""
    )


def loading_screen():
    print("\nSYSTEM 67 IS INITIALIZING...\n")
    time.sleep(1)

    progress_numbers = [
        1, 2, 12, 25, 30, 31, 32, 35, 39,
        50, 51, 52, 72, 73, 81,
        92, 93, 95, 96, 97, 98, 99, 100
    ]

    for progress in progress_numbers:
        print(f"Processing Data %{progress}...")
        time.sleep(0.15)

    print()
    print("Loading 67OS...")
    time.sleep(1)

    boot_messages = [
        "Loading AI Core...",
        "Loading Python Engine...",
        "Loading Inventory System...",
        "Loading Achievement System...",
        "Loading Heaven...",
        "Loading Hell...",
        "Connecting to Server 67...",
    ]

    for message in boot_messages:
        print(message)
        time.sleep(0.5)

    print("\nLoading complete.")
    print("67OS is ready.")
    time.sleep(1)


def show_health():
    hearts = "❤️" * player["health"]
    empty_hearts = "🖤" * (5 - player["health"])
    print(f"Health: {hearts}{empty_hearts}")


def get_level():
    return player["xp"] // 50 + 1


def show_status():
    print("\n================ PLAYER STATUS ================")
    print(f"Name: {player['name']}")
    print(f"Age: {player['age']}")
    show_health()
    print(f"XP: {player['xp']}")
    print(f"Level: {get_level()}")

    if player["inventory"]:
        print("Inventory:")
        for item in player["inventory"]:
            print(f"  • {item}")
    else:
        print("Inventory: Empty")

    if player["achievements"]:
        print("Achievements:")
        for achievement in player["achievements"]:
            print(f"  🏆 {achievement}")
    else:
        print("Achievements: None")

    print("================================================")


def add_item(item):
    if item not in player["inventory"]:
        player["inventory"].append(item)
        print(f"\n🎒 Item collected: {item}")


def remove_item(item):
    if item in player["inventory"]:
        player["inventory"].remove(item)


def add_xp(amount):
    old_level = get_level()
    player["xp"] += amount
    new_level = get_level()

    print(f"⭐ You gained {amount} XP!")

    if new_level > old_level:
        print(f"🌟 LEVEL UP! You are now Level {new_level}!")


def unlock_achievement(name):
    if name not in player["achievements"]:
        player["achievements"].append(name)
        print("\n🏆 ACHIEVEMENT UNLOCKED!")
        print(f"🏆 {name}")


def lose_health(amount=1):
    player["health"] -= amount

    if player["health"] < 0:
        player["health"] = 0

    print(f"\n💥 You lost {amount} health!")
    show_health()


def heal(amount=1):
    player["health"] += amount

    if player["health"] > 5:
        player["health"] = 5

    print(f"\n💚 You recovered {amount} health!")
    show_health()


def game_over():
    print(
        """
============================================================
                        GAME OVER
============================================================

You ran out of health.

The Gatekeeper sends you back to the beginning of time.

Ending unlocked: Normal Ending
"""
    )

    raise SystemExit


# ============================================================
# INTRODUCTION
# ============================================================

def introduction():
    show_title()

    print(
        """
You wake up inside a strange digital world.

The room is completely dark.

Suddenly, a glowing screen appears in front of you.
"""
    )

    loading_screen()

    print(
        """

A small robot rolls toward you.

Its eyes glow bright blue.

67-BOT:
"Welcome, traveler.

Before you may continue,
I must identify you."
"""
    )

    player["name"] = input("Q: What is your name? A: ").strip()

    if not player["name"]:
        player["name"] = "Unknown Traveler"

    print(f"\n67-BOT: Hello, {player['name']}.")

    while True:
        age = input("Q: How old are you? A: ").strip()

        if not age.isdigit():
            print("67-BOT: Please enter your age using numbers.")
            continue

        print(f"\n67-BOT: Hey {player['name']}, you are {age} years old.")

        confirm = input(
            f"Are you really {age} years old? (Y/N): "
        ).strip().upper()

        if confirm == "Y":
            player["age"] = age
            print("67-BOT: Identity confirmed.")
            break

        elif confirm == "N":
            print("67-BOT: Then please enter your age again.")

        else:
            print("Please enter Y or N.")

    unlock_achievement("First Steps")
    add_item("🍪 Cookie")
    add_xp(10)

    pause()


# ============================================================
# TIME PUZZLE
# ============================================================

def time_puzzle():
    print(
        """
============================================================
                      THE TIME ROOM
============================================================

The floor begins shaking.

The room spins faster and faster.

Clocks fly through the air.
Years flash across the walls.

67-BOT:
"I am lost in time!

Tell me what year it is!"
"""
    )

    while True:
        year = input("Q: What year is it? A: ").strip()

        if not year.isdigit():
            print("67-BOT: Please enter a year using numbers.")
            continue

        answer = input(
            f"Is it really the year {year}? (Y/N): "
        ).strip().upper()

        if answer == "Y":
            print(f"\n67-BOT: Thank you! The year is {year}.")
            add_xp(10)
            unlock_achievement("Time Traveler")
            break

        elif answer == "N":
            print("67-BOT: Try entering the year again.")

        else:
            print("Please enter Y or N.")

    pause()


# ============================================================
# SERVER CODE
# ============================================================

def server_code():
    print(
        """
============================================================
                     THE LOCKED SERVER
============================================================

A giant steel door blocks your path.

Red lights begin flashing.

SERVER:
"ENTER THE TWO-DIGIT ACCESS CODE."
"""
    )

    attempts = 0

    while True:
        number = input("Access code: ").strip()
        attempts += 1

        if number == "67":
            print("\n✅ ACCESS GRANTED!")
            print("The giant server door opens.")
            add_xp(20)

            if attempts == 1:
                unlock_achievement("Code Master")

            break

        print("❌ ACCESS DENIED. Try again.")

        if attempts == 3:
            print(
                '67-BOT whispers: '
                '"The answer may be hidden in the game title..."'
            )

    pause()


# ============================================================
# RANDOMIZED QUIZ
# ============================================================

def randomized_quiz():
    answers = [
        ("Answer the question repeatedly", False),
        ("Enter another server", False),
        ("Refresh the page", True),
    ]

    print(
        """
============================================================
                    THE GLITCHED PAGE
============================================================

The same request appears on the screen
again and again.

67-BOT:
"What should you do when the same request
appears again?"
"""
    )

    while True:
        random.shuffle(answers)

        print()

        for number, answer_data in enumerate(answers, start=1):
            print(f"{number}. {answer_data[0]}")

        choice = input("\nChoose 1, 2, or 3: ").strip()

        if choice not in ("1", "2", "3"):
            print("Please enter only 1, 2, or 3.")
            continue

        selected_answer = answers[int(choice) - 1]

        if selected_answer[1]:
            print("\n✅ Correct! Refresh the page.")
            add_xp(20)
            unlock_achievement("Glitch Fixer")
            break

        print("\n❌ Incorrect!")
        lose_health()

        if player["health"] == 0:
            game_over()

        print("The answers have been mixed again!")

    pause()


# ============================================================
# MINI-GAME: NUMBER GUESSING
# ============================================================

def number_guessing_game():
    secret_number = random.randint(1, 10)
    attempts = 4

    print(
        """
============================================================
                    NUMBER GUESSING ROOM
============================================================

The Python Wizard appears in a cloud of smoke.

PYTHON WIZARD:
"I have chosen a number from 1 to 10.

You have four attempts to find it."
"""
    )

    while attempts > 0:
        guess = input(
            f"Attempts remaining: {attempts}. Guess: "
        ).strip()

        if not guess.isdigit():
            print("Please enter a whole number.")
            continue

        guess = int(guess)

        if guess < 1 or guess > 10:
            print("Please enter a number from 1 to 10.")
            continue

        if guess == secret_number:
            print("\n🎉 Correct!")
            add_xp(30)
            add_item("💎 Diamond")
            unlock_achievement("Number Detective")
            pause()
            return

        attempts -= 1

        if guess < secret_number:
            print("The secret number is higher.")
        else:
            print("The secret number is lower.")

    print(f"\nThe secret number was {secret_number}.")
    lose_health()

    if player["health"] == 0:
        game_over()

    pause()
# ============================================================
# MINI-GAME: ROCK PAPER SCISSORS
# ============================================================

def rock_paper_scissors():
    choices = {
        "1": "rock",
        "2": "paper",
        "3": "scissors",
    }

    move_symbols = {
        "rock": "🪨",
        "paper": "📄",
        "scissors": "✂️",
    }

    print(
        """
============================================================
                    ROCK PAPER SCISSORS
============================================================

You enter an enormous stone arena.

A Stone Warrior rises from the ground.

STONE WARRIOR:
"Defeat me to continue!"

1. Rock
2. Paper
3. Scissors
"""
    )

    while True:
        player_choice = input("Choose 1, 2, or 3: ").strip()

        if player_choice not in choices:
            print("Please enter only 1, 2, or 3.")
            continue

        player_move = choices[player_choice]
        enemy_move = random.choice(list(choices.values()))

        print(
            f"\nYou chose: "
            f"{move_symbols[player_move]} {player_move.title()}"
        )

        time.sleep(0.5)

        print(
            f"The Stone Warrior chose: "
            f"{move_symbols[enemy_move]} {enemy_move.title()}"
        )

        if player_move == enemy_move:
            print("\nIt is a tie!")
            print("The Stone Warrior demands another round.")
            continue

        player_wins = (
            player_move == "rock" and enemy_move == "scissors"
            or player_move == "paper" and enemy_move == "rock"
            or player_move == "scissors" and enemy_move == "paper"
        )

        if player_wins:
            print("\n⚔️ You defeated the Stone Warrior!")
            print("The warrior kneels and gives you a Golden Key.")

            add_xp(25)
            add_item("🗝️ Golden Key")
            unlock_achievement("Stone Champion")
            break

        print("\nThe Stone Warrior wins this round.")
        lose_health()

        if player["health"] == 0:
            game_over()

        print("You may challenge the warrior again.")

    pause()


# ============================================================
# RANDOM EVENT: DRAGON
# ============================================================

def dragon_event():
    print(
        """
============================================================
                      RANDOM EVENT
============================================================

The ground suddenly shakes.

A gigantic dragon lands in front of you!

🐉 DRAGON:
"ROOOOOOOAR!"

What will you do?

1. Fight the dragon
2. Run away
3. Feed it a cookie
"""
    )

    while True:
        choice = input("Choose 1, 2, or 3: ").strip()

        if choice == "1":
            print("\nYou charge toward the dragon!")

            time.sleep(1)

            if random.randint(1, 2) == 1:
                print("⚔️ You dodge its flames.")
                print("You defeat the dragon!")

                add_xp(40)
                add_item("🐉 Dragon Scale")
                unlock_achievement("Dragon Fighter")

            else:
                print("🔥 The dragon blasts you with smoke!")
                lose_health(2)

                if player["health"] == 0:
                    game_over()

            break

        elif choice == "2":
            print("\nYou run away as fast as possible.")
            print("You escape, but the dragon steals 10 XP.")

            player["xp"] = max(0, player["xp"] - 10)

            print(f"Your XP is now {player['xp']}.")
            break

        elif choice == "3":
            if "🍪 Cookie" in player["inventory"]:
                print("\nYou hold out your cookie.")

                time.sleep(1)

                print("The dragon carefully eats it.")
                print("The dragon loves the cookie!")
                print("It decides to become your friend.")

                remove_item("🍪 Cookie")
                add_item("🐉 Friendly Dragon")
                add_xp(30)
                unlock_achievement("Dragon Friend")

            else:
                print("\nYou search your inventory...")
                print("You do not have a cookie!")

                lose_health()

                if player["health"] == 0:
                    game_over()

            break

        else:
            print("Please choose only 1, 2, or 3.")

    pause()


# ============================================================
# RANDOM EVENT: TREASURE
# ============================================================

def treasure_event():
    print(
        """
============================================================
                      RANDOM EVENT
============================================================

A beam of golden light shines from behind a rock.

You discover a glowing treasure chest!
"""
    )

    if "🗝️ Golden Key" in player["inventory"]:
        print("Your Golden Key begins glowing.")
        print("You place it inside the lock...")

        time.sleep(1)

        print("CLICK!")
        print("The treasure chest opens!")

        reward = random.choice(
            [
                "💎 Giant Diamond",
                "🍪 Golden Cookie",
                "🧪 Health Potion",
            ]
        )

        add_item(reward)
        add_xp(25)
        unlock_achievement("Treasure Hunter")

        if reward == "🧪 Health Potion":
            print("You drink the Health Potion.")
            heal(2)

    else:
        print("The chest is locked.")
        print("You need a Golden Key to open it.")

    pause()


# ============================================================
# RANDOM EVENT: PYTHON WIZARD
# ============================================================

def wizard_event():
    wizard_messages = [
        (
            "Use loops wisely, young programmer.\n"
            "A loop repeats code until its condition changes."
        ),
        (
            "Functions help organize large programs.\n"
            "Each function should have one main job."
        ),
        (
            "Never fear an error message.\n"
            "It usually tells you exactly where to look."
        ),
        (
            "Indentation is powerful.\n"
            "It tells Python which lines belong together."
        ),
        (
            "Lists can hold many values.\n"
            "Dictionaries connect keys to useful information."
        ),
    ]

    print(
        """
============================================================
                      RANDOM EVENT
============================================================

A cloud of purple smoke appears.

🧙 The Python Wizard steps out of the smoke.
"""
    )

    print("\nPYTHON WIZARD:")
    print(f'"{random.choice(wizard_messages)}"')

    add_xp(10)

    if random.randint(1, 3) == 1:
        print("\nThe wizard gives you a magical item.")
        add_item("📜 Python Scroll")

    pause()


# ============================================================
# CHOOSE A RANDOM EVENT
# ============================================================

def random_event():
    event = random.choice(
        [
            "dragon",
            "treasure",
            "wizard",
        ]
    )

    if event == "dragon":
        dragon_event()

    elif event == "treasure":
        treasure_event()

    else:
        wizard_event()


# ============================================================
# NPC HALL
# ============================================================

def npc_room():
    print(
        """
============================================================
                         NPC HALL
============================================================

You enter a long hallway filled with glowing doors.

Three characters wait inside:

1. Talk to the Angel
2. Talk to the Devil
3. Talk to the Python Wizard
4. View your status
5. Continue your journey
"""
    )

    while True:
        choice = input("\nChoose 1, 2, 3, 4, or 5: ").strip()

        if choice == "1":
            print(
                """
😇 ANGEL:
"Welcome, traveler.

Your choices create your future.
Be careful when you reach the Final Gate.

The number 67 leads toward the light."
"""
            )

        elif choice == "2":
            print(
                """
👹 DEVIL:
"Choose 41 at the Final Gate.

I promise that nothing bad will happen.

Probably."
"""
            )

        elif choice == "3":
            print(
                """
🧙 PYTHON WIZARD:
"Use functions to organize large programs.

Use loops when something must repeat.

And always remember:
Python indentation controls which lines belong together."
"""
            )

            if "📜 Python Scroll" in player["inventory"]:
                print(
                    """
The wizard notices your Python Scroll.

PYTHON WIZARD:
"You have studied my scroll.

Accept this reward."
"""
                )

                add_xp(20)
                unlock_achievement("Wizard's Student")

        elif choice == "4":
            show_status()

        elif choice == "5":
            print("\nYou say goodbye to the three characters.")
            break

        else:
            print("Please choose 1, 2, 3, 4, or 5.")

    pause()


# ============================================================
# MEMORY MINI-GAME
# ============================================================

def memory_game():
    symbols = ["67", "🐍", "🍪", "💎"]

    symbol_words = {
        "67": "67",
        "🐍": "snake",
        "🍪": "cookie",
        "💎": "diamond",
    }

    pattern = [random.choice(symbols) for _ in range(4)]

    print(
        """
============================================================
                       MEMORY GAME
============================================================

A metal door displays four glowing symbols.

Remember their exact order.
"""
    )

    print("\n" + "  ".join(pattern))

    input("\nPress Enter when you have remembered them...")

    # Push the pattern upward so it is harder to see.
    print("\n" * 25)

    print("You may enter either the symbols or their names.")
    print("Example: snake diamond 67 cookie")

    answer = input(
        "\nType the four answers in order, separated by spaces: "
    ).strip().lower().split()

    expected_words = [
        symbol_words[symbol]
        for symbol in pattern
    ]

    if answer == pattern or answer == expected_words:
        print("\n🧠 Perfect memory!")

        add_xp(35)
        unlock_achievement("Memory Master")

    else:
        print("\nThat was not the correct pattern.")

        print("\nThe correct symbols were:")
        print("  ".join(pattern))

        print("\nIn words:")
        print("  ".join(expected_words))

        lose_health()

        if player["health"] == 0:
            game_over()

    pause()


# ============================================================
# MINI-GAME: MATH DUEL
# ============================================================

def math_duel():
    print(
        """
============================================================
                         MATH DUEL
============================================================

A Math Guardian blocks the next door.

MATH GUARDIAN:
"Answer three questions correctly to pass!"
"""
    )

    correct_count = 0
    question_number = 1

    while correct_count < 3:
        number1 = random.randint(1, 20)
        number2 = random.randint(1, 20)
        operation = random.choice(["+", "-", "×"])

        if operation == "+":
            correct_answer = number1 + number2

        elif operation == "-":
            # Keep subtraction answers nonnegative.
            if number2 > number1:
                number1, number2 = number2, number1

            correct_answer = number1 - number2

        else:
            number1 = random.randint(1, 10)
            number2 = random.randint(1, 10)
            correct_answer = number1 * number2

        answer = input(
            f"\nQuestion {question_number}: "
            f"What is {number1} {operation} {number2}? "
        ).strip()

        if answer.lstrip("-").isdigit() and int(answer) == correct_answer:
            print("✅ Correct!")
            correct_count += 1
            question_number += 1

            print(f"Score: {correct_count}/3")

        else:
            print(f"❌ Incorrect. The answer was {correct_answer}.")
            lose_health()

            if player["health"] == 0:
                game_over()

    print("\n⚔️ You defeated the Math Guardian!")
    add_xp(40)
    unlock_achievement("Math Champion")

    pause()


# ============================================================
# MINI-GAME: MAZE
# ============================================================

def maze_game():
    print(
        """
============================================================
                       DIGITAL MAZE
============================================================

You enter a maze inside the 67OS computer.

67-BOT:
"Find the exit.

One wrong path may cost health."
"""
    )

    location = "entrance"

    while True:
        if location == "entrance":
            print(
                """
You stand at the maze entrance.

1. Take the blue hallway
2. Take the red hallway
3. View status
"""
            )

            choice = input("Choose: ").strip()

            if choice == "1":
                print("\nYou enter the blue hallway.")
                location = "blue room"

            elif choice == "2":
                print("\nA security laser hits you!")
                lose_health()

                if player["health"] == 0:
                    game_over()

            elif choice == "3":
                show_status()

            else:
                print("Please choose 1, 2, or 3.")

        elif location == "blue room":
            print(
                """
You find two doors.

1. Open the door marked 67
2. Open the door marked 41
3. Return to the entrance
"""
            )

            choice = input("Choose: ").strip()

            if choice == "1":
                print("\nThe door opens into a golden room!")
                location = "golden room"

            elif choice == "2":
                print("\nA trapdoor opens beneath you!")
                lose_health()

                if player["health"] == 0:
                    game_over()

                location = "entrance"

            elif choice == "3":
                location = "entrance"

            else:
                print("Please choose 1, 2, or 3.")

        elif location == "golden room":
            print(
                """
A final keypad blocks the exit.

Enter the secret two-digit code.
"""
            )

            code = input("Code: ").strip()

            if code == "67":
                print("\n✅ The maze exit opens!")
                add_xp(30)
                add_item("🧭 Digital Compass")
                unlock_achievement("Maze Explorer")
                break

            print("❌ Incorrect code.")
            print("The room sends you back to the entrance.")
            location = "entrance"

    pause()


# ============================================================
# INVENTORY CHALLENGE
# ============================================================

def inventory_challenge():
    print(
        """
============================================================
                    INVENTORY CHALLENGE
============================================================

A Guardian Robot scans your inventory.

GUARDIAN ROBOT:
"Show me an item that proves your adventures."
"""
    )

    show_status()

    useful_items = [
        "💎 Diamond",
        "🗝️ Golden Key",
        "🐉 Dragon Scale",
        "🐉 Friendly Dragon",
        "📜 Python Scroll",
        "🧭 Digital Compass",
    ]

    available_items = [
        item
        for item in useful_items
        if item in player["inventory"]
    ]

    if available_items:
        chosen_item = random.choice(available_items)

        print(f"\nYou show the robot: {chosen_item}")
        print("The robot accepts your proof.")

        add_xp(20)
        unlock_achievement("Prepared Traveler")

    else:
        print("\nYou have no special proof.")
        print("The robot allows you through, but takes one health.")

        lose_health()

        if player["health"] == 0:
            game_over()

    pause()


# ============================================================
# FINAL JOURNEY PREPARATION
# ============================================================

def final_journey():
    print(
        """
============================================================
                    THE FINAL JOURNEY
============================================================

The trials are complete.

A glowing staircase rises into the clouds.

67-BOT:
"Your health, XP, inventory, achievements,
and decisions have brought you this far.

The Final Gate is waiting."
"""
    )

    show_status()

    if player["xp"] >= 200:
        unlock_achievement("Experienced Traveler")

    if len(player["inventory"]) >= 5:
        unlock_achievement("Collector")

    if player["health"] == 5:
        unlock_achievement("Untouchable")

    pause()
# ============================================================
# ENDING: DEVELOPER
# ============================================================

def developer_ending():
    print(
        """
============================================================
                   💻 DEVELOPER ENDING 💻
============================================================

The Final Gate suddenly disappears.

A glowing keyboard falls from the sky.

The Python Wizard steps forward.

🧙 PYTHON WIZARD:
"You no longer need to play this world.

You have learned enough to create your own."

The walls of 67OS transform into Python code.

You gain access to every variable,
every function, and every secret.

You become the developer of
THE 67 CHALLENGE.
"""
    )

    unlock_achievement("Developer Ending")
    add_xp(500)
    show_status()

    print("\nThank you for playing!")
    raise SystemExit


# ============================================================
# ENDING: COOKIE
# ============================================================

def cookie_ending():
    print(
        """
============================================================
                     🍪 COOKIE ENDING 🍪
============================================================

You hold the Golden Cookie above your head.

The cookie begins glowing brighter and brighter.

Suddenly...

Every mountain becomes a cookie.
Every building becomes a cookie.
Every planet becomes a cookie.

The Stone Warrior becomes a cookie.
The dragon becomes a cookie.
Even the Devil becomes a cookie.

👹 COOKIE DEVIL:
"This is not what I expected."

The entire universe is now made of cookies.

COOKIE ENDING COMPLETE!
"""
    )

    unlock_achievement("Cookie Ending")
    add_xp(300)
    add_item("🍪 Infinite Golden Cookie")

    show_status()

    print("\nThank you for playing!")
    raise SystemExit


# ============================================================
# ENDING: SECRET 67
# ============================================================

def secret_ending():
    print(
        """
============================================================
                    🌟 SECRET ENDING 🌟
============================================================

You enter 67 for the second time.

The entire world freezes.

The Angel stops moving.
The Devil stops moving.
Even time itself stops.

67-BOT slowly removes its helmet.

Inside the robot is a glowing golden light.

67-BOT:
"I created this digital world.

Very few travelers discover the true code.

You have unlocked the power of 67."
"""
    )

    unlock_achievement("Secret 67 Ending")

    secret_items = [
        "🍪 Infinite Cookie",
        "🗝️ Master Key",
        "💎 Infinite Diamond",
        "🐍 Python Crown",
        "👑 Crown of 67",
        "🚀 67OS Starship",
    ]

    for item in secret_items:
        add_item(item)

    add_xp(670)

    print(
        """
You now possess:

✓ Infinite Cookies
✓ Infinite Python Knowledge
✓ Infinite Money
✓ The House Truck
✓ Every item
✓ Every achievement
✓ Complete control of 67OS
"""
    )

    show_status()

    print(
        """
============================================================
                SECRET ENDING COMPLETE
============================================================

You are now the ruler of System 67.

Thank you for playing!
"""
    )

    raise SystemExit


# ============================================================
# ENDING: NORMAL HEAVEN
# ============================================================

def heaven_ending():
    print(
        """
============================================================
                    ✨ HEAVEN ENDING ✨
============================================================

The enormous golden gate begins to open.

Bright clouds fill the sky.

The Angel smiles.

😇 ANGEL:
"You chose wisely.

Welcome to the Heaven Side."

Beyond the gate, you see floating islands,
cookie castles, golden cities,
and enormous House Trucks driving through the clouds.
"""
    )

    unlock_achievement("Heaven Ending")
    add_xp(67)

    pause()

    # heaven_game() will be added in Part 3B.
    heaven_game()


# ============================================================
# HELL SIDE INTRODUCTION
# ============================================================

def show_hell_title():
    print(
        """
============================================================
                    🔥 THE HELL SIDE 🔥
============================================================
"""
    )


def hell_status(question_count, hell_day):
    print(
        f"""
---------------- HELL STATUS ----------------
Day in Hell: {hell_day}
Questions answered: {question_count}
Escape probability: 0.000000%
---------------------------------------------
"""
    )


def hell_question_event(question_count):
    events = [
        """
A ceiling fan starts spinning extremely slowly.

👹 DEVIL:
"I set it to the most annoying speed possible."
""",
        """
A printer appears.

It prints one blank page every seven seconds.
""",
        """
Your chair becomes slightly less comfortable.
""",
        """
An advertisement begins playing.

There is no Skip button.
""",
        """
The lights flicker.

A voice whispers:
"Question loading..."
""",
        """
A computer update begins.

Estimated time remaining:
67 years.
""",
        """
A mosquito enters the room.

It refuses to leave.
""",
        """
The keyboard changes every key into the number 4.

Then it changes back.
""",
    ]

    if question_count > 0 and question_count % 4 == 0:
        print(random.choice(events))


# ============================================================
# HELL MINI-GAME: IMPOSSIBLE BUTTON
# ============================================================

def impossible_button():
    print(
        """
============================================================
                  THE IMPOSSIBLE BUTTON
============================================================

A glowing EXIT button appears!

1. Press EXIT
2. Do not press it
"""
    )

    choice = input("Choose 1 or 2: ").strip()

    if choice == "1":
        print(
            """
You press the EXIT button.

The button displays:

    THANK YOU FOR PRESSING THE
    CONTINUE QUESTIONS BUTTON.
"""
        )

    elif choice == "2":
        print(
            """
You refuse to press it.

The button presses itself.

It displays:

    QUESTIONS CONTINUE.
"""
        )

    else:
        print(
            """
The machine does not understand your answer.

It decides that you pressed the button anyway.
"""
        )


# ============================================================
# HELL MINI-GAME: FAKE LOADING SCREEN
# ============================================================

def hell_loading_screen():
    print(
        """
A loading screen appears.

It claims that an exit is being prepared.
"""
    )

    fake_progress = [
        1, 5, 12, 19, 33, 41, 52, 66, 67, 68, 82, 95, 99
    ]

    for progress in fake_progress:
        print(f"Preparing exit... %{progress}")
        time.sleep(0.08)

    print("Preparing exit... %100")
    time.sleep(0.5)

    print(
        """
ERROR:

Exit could not be loaded.

Reason:
You selected 41.
"""
    )


# ============================================================
# HELL MINI-GAME: DEVIL'S GUESSING GAME
# ============================================================

def devil_guessing_game():
    secret = random.randint(1, 5)

    print(
        """
============================================================
                 DEVIL'S GUESSING GAME
============================================================

👹 DEVIL:
"I chose a number from 1 to 5.

Guess correctly and I will give you...

another question."
"""
    )

    answer = input("Your guess: ").strip()

    if answer.isdigit() and int(answer) == secret:
        print(
            """
Correct!

As promised, you receive another question.
"""
        )

    else:
        print(f"\nIncorrect. The number was {secret}.")
        print("Your punishment is another question.")


# ============================================================
# HELL SIDE
# ============================================================

def hell_side():
    show_hell_title()

    print(
        """
The ground disappears beneath your feet.

You fall through darkness for what feels like hours.

Eventually, you land inside a small room.

The room contains:

• One uncomfortable chair
• One keyboard
• One flickering screen
• One infinite question machine
• No visible door

The Devil appears on the screen.

👹 DEVIL:
"You selected 41.

Welcome to the Eternal Quiz."
"""
    )

    unlock_achievement("Entered Hell")

    questions = [
        ("What is 6 + 7? ", "13"),
        ("What is 10 - 3? ", "7"),
        ("What number normally opens Heaven? ", "67"),
        ("What is 5 × 5? ", "25"),
        ("Type the word Python: ", "python"),
        ("How many letters are in banana? ", "6"),
        ("What is 100 - 33? ", "67"),
        ("What is 4 + 1? ", "5"),
        ("What is 8 × 8? ", "64"),
        ("What is 70 - 3? ", "67"),
        ("Type the word cookie: ", "cookie"),
        ("What number did you choose to enter Hell? ", "41"),
    ]

    devil_messages = [
        "You still think you will escape?",
        "The questions have only just begun.",
        "I hope you enjoy mathematics.",
        "Your chair is now slightly less comfortable.",
        "The Exit button has been moved again.",
        "Excellent. Only infinity more questions remain.",
        "Perhaps choosing 41 was not your best decision.",
        "I upgraded the question machine. It is now slower.",
        "You may leave whenever never arrives.",
        "The next question is extremely important. Probably.",
    ]

    question_count = 0
    hell_day = 1

    while True:
        try:
            if question_count > 0 and question_count % 5 == 0:
                hell_day += 1

                print(
                    f"""
============================================================
                     DAY {hell_day} IN HELL
============================================================
"""
                )

                print(f'👹 DEVIL: "{random.choice(devil_messages)}"')

            hell_question_event(question_count)

            if question_count > 0 and question_count % 7 == 0:
                random_hell_game = random.choice(
                    [
                        impossible_button,
                        hell_loading_screen,
                        devil_guessing_game,
                    ]
                )

                random_hell_game()

            question, correct_answer = random.choice(questions)

            print(f"\nQuestion #{question_count + 1}")
            answer = input(question).strip().lower()

            question_count += 1

            if answer in ("exit", "quit", "leave"):
                print(
                    """
👹 DEVIL:
"There is no ordinary exit from the Hell Side."
"""
                )

            elif (
                answer == "67"
                and "🗝️ Golden Key" in player["inventory"]
            ):
                print(
                    """
Your Golden Key begins glowing.

A tiny golden door appears behind the question machine.

You place the key inside the lock.

CLICK!

The hidden door opens!
"""
                )

                unlock_achievement("Escaped Hell")
                add_xp(100)

                print(
                    """
👹 DEVIL:
"Wait! That key was not supposed to work!"

You run through the hidden door.

The door closes behind you.

You escaped the Hell Side!
"""
                )

                pause()
                heaven_ending()
                return

            elif answer == correct_answer:
                print("✅ Correct—but the questions continue!")

                if question_count % 3 == 0:
                    add_xp(1)

            else:
                print("❌ Incorrect—but the questions continue!")

            if question_count == 10:
                unlock_achievement("Ten Questions in Hell")

            if question_count == 25:
                unlock_achievement("Hell Quiz Survivor")

            if question_count == 67:
                unlock_achievement("Question 67")

            if question_count % 10 == 0:
                hell_status(question_count, hell_day)

        except KeyboardInterrupt:
            print(
                """
🔥 Ctrl+C detected.

👹 DEVIL:
"Nice try. Ctrl+C cannot save you here."
"""
            )

        except EOFError:
            print(
                """
🔥 Ctrl+D detected.

👹 DEVIL:
"Nice try. Ctrl+D cannot save you either."
"""
            )

        # Closing the terminal or stopping Python externally
        # can still stop the game. That is intentional.


# ============================================================
# FINAL GATE
# ============================================================

def final_gate():
    while True:
        print(
            """
============================================================
                     THE FINAL GATE
============================================================

You arrive at a gigantic gate floating above the clouds.

The left side shines with golden light.

The right side burns with red fire.

The Angel stands beside the golden path.
The Devil stands beside the burning path.

😇 ANGEL:
"One path leads to Heaven."

👹 DEVIL:
"The other path leads somewhere much more interesting."

Two enormous buttons glow on the gate:

                         [67]  [41]

You also notice strange words carved underneath:

    DEVELOPER
    COOKIE
"""
        )

        first_choice = input(
            "Choose 67 or 41: "
        ).strip()

        choice_lower = first_choice.lower()

        if first_choice == "67":
            print(
                """
The golden button begins glowing.

The gate speaks:

"To confirm your path,
enter your choice one final time."
"""
            )

            second_choice = input("Final choice: ").strip()

            if second_choice == "67":
                secret_ending()

            else:
                heaven_ending()

            return

        elif first_choice == "41":
            hell_side()
            return

        elif choice_lower == "developer":
            developer_ending()

        elif choice_lower == "cookie":
            if "🍪 Golden Cookie" in player["inventory"]:
                cookie_ending()

            else:
                print(
                    """
The Cookie Door remains locked.

A message appears:

    GOLDEN COOKIE REQUIRED
"""
                )

        elif choice_lower == "status":
            show_status()

        else:
            print("\nThe Final Gate rejects your answer.")
            lose_health()

            if player["health"] == 0:
                game_over()

            print("The gate allows you to try again.")
# ============================================================
# HEAVEN EVENTS
# ============================================================

def heaven_gift_event():
    gifts = [
        "💎 Cloud Diamond",
        "🍪 Star Cookie",
        "👑 Heaven Crown",
        "🪽 Angel Feather",
        "🌟 Golden Star",
    ]

    gift = random.choice(gifts)

    print(
        """
============================================================
                    HEAVENLY GIFT
============================================================

A glowing present falls gently from the clouds.
"""
    )

    add_item(gift)
    add_xp(15)


def heaven_angel_event():
    messages = [
        "Use your abilities wisely.",
        "Every new day gives you another choice.",
        "The best power is the one you enjoy.",
        "You have done well, traveler.",
        "Heaven remembers every achievement.",
    ]

    print(
        """
============================================================
                    ANGEL VISIT
============================================================

The Angel appears beside you.
"""
    )

    print(f'\n😇 ANGEL: "{random.choice(messages)}"')
    add_xp(10)


def heaven_cookie_event():
    print(
        """
============================================================
                    COOKIE RAIN
============================================================

The clouds begin raining cookies!

Chocolate chip cookies.
Sugar cookies.
Giant golden cookies.
Tiny star-shaped cookies.
"""
    )

    add_item("🍪 Cookie Rain Trophy")
    add_xp(20)
    unlock_achievement("Cookie Collector")


def heaven_dragon_event():
    print(
        """
============================================================
                  FRIENDLY DRAGON VISIT
============================================================

A friendly dragon flies through the clouds.

It lands beside you and offers you a ride.
"""
    )

    print("You fly over Heaven on the dragon's back.")
    add_xp(25)

    if "🐉 Friendly Dragon" not in player["inventory"]:
        add_item("🐉 Heaven Dragon Friend")


def random_heaven_event():
    event = random.choice(
        [
            heaven_gift_event,
            heaven_angel_event,
            heaven_cookie_event,
            heaven_dragon_event,
        ]
    )

    event()


# ============================================================
# HEAVEN JOURNAL
# ============================================================

def show_heaven_journal(journal):
    print(
        """
============================================================
                     HEAVEN JOURNAL
============================================================
"""
    )

    if not journal:
        print("Your journal is empty.")
        return

    for entry in journal:
        print(f"• {entry}")


# ============================================================
# HEAVEN ABILITY EXPERIENCES
# ============================================================

def use_infinite_cookies():
    print(
        """
🍪 INFINITE COOKIES ACTIVATED

Cookie castles rise from the clouds.

Every cookie flavor imaginable appears:

• Chocolate chip
• Sugar cookie
• Rainbow cookie
• Golden cookie
• Python-shaped cookie
• Giant cookie planets

You can eat as many as you want.
The cookies never run out.
"""
    )

    add_item("🍪 Heavenly Cookie")
    add_xp(20)
    unlock_achievement("Infinite Cookie Power")


def use_python_knowledge():
    print(
        """
🐍 INFINITE PYTHON KNOWLEDGE ACTIVATED

Every Python command instantly makes sense.

You now understand:

• Variables
• Lists
• Dictionaries
• Loops
• Functions
• Classes
• Files
• Games
• Artificial intelligence

You build a game with one million levels
in only a few minutes.
"""
    )

    add_item("🐍 Python Master Crown")
    add_xp(67)
    unlock_achievement("Python Master")


def use_infinite_money():
    print(
        """
💵 INFINITE MONEY ACTIVATED

Your wallet begins glowing.

Your bank account now contains:

$∞

You buy:

• A private moon
• A giant computer
• A fleet of House Trucks
• A cookie factory
• A dragon airport
• Planet 67

The money never runs out.
"""
    )

    add_item("💵 Infinite Wallet")
    add_xp(30)
    unlock_achievement("Infinite Wealth")


def use_house_truck():
    print(
        """
🏠 HOUSE TRUCK ACTIVATED

A gigantic House Truck drives through the clouds.

Inside it are:

• Ten bedrooms
• A swimming pool
• A movie theater
• A game room
• A science laboratory
• A Python programming room
• A dragon garage
• A cookie kitchen
• A launch pad
• A secret room marked 67

The House Truck can drive anywhere,
even across oceans and through space.
"""
    )

    add_item("🏠 House Truck Key")
    add_xp(35)
    unlock_achievement("House Truck Owner")


def use_every_power():
    print(
        """
✨ EVERY HEAVENLY POWER ACTIVATED ✨

The secret code 67 restores everything.

You now have:

🍪 Infinite Cookies
🐍 Infinite Python Knowledge
💵 Infinite Money
🏠 The House Truck

You program perfectly inside your House Truck
while eating infinite cookies.

Your bank account contains infinite money.

Your House Truck drives to Planet 67.
"""
    )

    add_item("✨ Power of 67")
    add_xp(100)
    unlock_achievement("All Powers Restored")


# ============================================================
# HEAVEN DAY MENU
# ============================================================

def heaven_day_menu(day, todays_ability, journal):
    while True:
        print(
            f"""
============================================================
                  HEAVEN — DAY {day}
============================================================

Today's ability:

{todays_ability}

What would you like to do?

1. Enjoy today's ability
2. Explore Heaven
3. View player status
4. View Heaven journal
5. Go to sleep
6. End the game
"""
        )

        action = input("Choose 1, 2, 3, 4, 5, or 6: ").strip()

        if action == "1":
            print(f"\nYou continue enjoying {todays_ability}.")

            random_result = random.randint(1, 4)

            if random_result == 1:
                print("A heavenly surprise appears!")
                random_heaven_event()

            elif random_result == 2:
                print("You discover a quiet floating island.")
                add_xp(5)

            elif random_result == 3:
                print("You spend the day having an amazing adventure.")
                add_xp(10)

            else:
                print("You relax and enjoy the peaceful clouds.")

            journal.append(
                f"Day {day}: Enjoyed {todays_ability}."
            )

        elif action == "2":
            random_heaven_event()

            journal.append(
                f"Day {day}: Explored Heaven."
            )

        elif action == "3":
            show_status()

        elif action == "4":
            show_heaven_journal(journal)

        elif action == "5":
            print(
                f"""
🌙 You lie down beneath the glowing stars.

The power of {todays_ability}
slowly begins to disappear.

You fall asleep.

Tomorrow, you may choose again.
"""
            )

            journal.append(
                f"Day {day}: Went to sleep."
            )

            return "sleep"

        elif action == "6":
            print(
                """
============================================================
                  HEAVEN ENDING COMPLETE
============================================================

You decide to remain in Heaven forever.

You live peacefully among the clouds.

You keep your achievements,
your memories,
and everything you learned.

Thank you for playing
THE 67 CHALLENGE!
"""
            )

            unlock_achievement("Eternal Heaven")
            show_status()
            raise SystemExit

        else:
            print("Please choose 1, 2, 3, 4, 5, or 6.")


# ============================================================
# HEAVEN ABILITY GAME
# ============================================================

def heaven_game():
    abilities = {
        "1": "🍪 Infinite Cookies",
        "2": "🐍 Infinite Python Knowledge",
        "3": "💵 Infinite Money",
        "4": "🏠 House Truck",
    }

    day = 1
    journal = []

    while True:
        print(
            f"""
============================================================
                      HEAVEN: DAY {day}
============================================================

You wake up on a soft cloud.

The Angel brings you the Ability Box.

You may choose exactly one ability today.

1. 🍪 Infinite Cookies
2. 🐍 Infinite Python Knowledge
3. 💵 Infinite Money
4. 🏠 House Truck

67. Restore every ability for today

S. Show player status
J. View Heaven journal
Q. Finish the game
"""
        )

        choice = input("Choice: ").strip().upper()

        if choice == "S":
            show_status()
            continue

        elif choice == "J":
            show_heaven_journal(journal)
            continue

        elif choice == "Q":
            print(
                """
============================================================
                  HEAVEN ENDING COMPLETE
============================================================

You decide to remain in Heaven forever.

Thank you for playing
THE 67 CHALLENGE!
"""
            )

            unlock_achievement("Eternal Heaven")
            show_status()
            raise SystemExit

        elif choice == "1":
            todays_ability = abilities[choice]

            print(f"\nYou selected {todays_ability}.")
            print("The other powers are locked until tomorrow.")

            use_infinite_cookies()

        elif choice == "2":
            todays_ability = abilities[choice]

            print(f"\nYou selected {todays_ability}.")
            print("The other powers are locked until tomorrow.")

            use_python_knowledge()

        elif choice == "3":
            todays_ability = abilities[choice]

            print(f"\nYou selected {todays_ability}.")
            print("The other powers are locked until tomorrow.")

            use_infinite_money()

        elif choice == "4":
            todays_ability = abilities[choice]

            print(f"\nYou selected {todays_ability}.")
            print("The other powers are locked until tomorrow.")

            use_house_truck()

        elif choice == "67":
            todays_ability = "✨ Every Heavenly Ability"

            print("\n✨ SECRET CODE ACCEPTED!")
            print("All four abilities are restored for today.")

            use_every_power()

        else:
            print("Please choose 1, 2, 3, 4, 67, S, J, or Q.")
            continue

        journal.append(
            f"Day {day}: Selected {todays_ability}."
        )

        result = heaven_day_menu(
            day,
            todays_ability,
            journal,
        )

        if result == "sleep":
            day += 1

            if day == 7:
                unlock_achievement("One Week in Heaven")

            if day == 30:
                unlock_achievement("One Month in Heaven")

            if day == 67:
                unlock_achievement("67 Days in Heaven")


# ============================================================
# GAME INTRODUCTION SUMMARY
# ============================================================

def show_game_rules():
    print(
        """
============================================================
                     HOW TO PLAY
============================================================

During the game, you can:

• Gain and lose health
• Earn XP
• Increase your level
• Collect inventory items
• Unlock achievements
• Complete mini-games
• Discover random events
• Talk to characters
• Reach different endings

Health reaches zero:
    Normal Game Over Ending

Choose 67 at the Final Gate:
    Heaven path

Choose 41 at the Final Gate:
    Hell path

Type DEVELOPER at the Final Gate:
    Developer Ending

Type COOKIE while holding a Golden Cookie:
    Cookie Ending

Enter 67 twice:
    Secret 67 Ending
"""
    )

    pause()


# ============================================================
# MAIN GAME
# ============================================================

def main():
    introduction()

    show_game_rules()

    time_puzzle()
    server_code()
    randomized_quiz()

    show_status()
    pause()

    number_guessing_game()

    random_event()

    rock_paper_scissors()

    npc_room()

    memory_game()

    math_duel()

    maze_game()

    random_event()

    inventory_challenge()

    final_journey()

    final_gate()


# ============================================================
# START THE GAME
# ============================================================

if __name__ == "__main__":
    try:
        main()

    except KeyboardInterrupt:
        print(
            """
\n============================================================
                      GAME CLOSED
============================================================

The 67 Challenge has been stopped.

Your progress was not saved.
"""
        )

    except EOFError:
        print(
            """
\n============================================================
                      GAME CLOSED
============================================================

Input ended unexpectedly.

Your progress was not saved.
"""
        )
