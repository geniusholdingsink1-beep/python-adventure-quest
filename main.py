def show_status(player_name, health, score):
    print("\n===== PLAYER STATUS =====")
    print(f"Player: {player_name}")
    print(f"Health: {health}")
    print(f"Condition: {get_health_status(health)}")
    print(f"Score: {score}")
    print("=========================")


def heal_player(health):
    health += 20
    if health > 100:
        health = 100
    return health


def get_health_status(health):
    if health <= 0:
        return "GAME OVER"
    elif health < 50:
        return "Critical"
    elif health < 100:
        return "Injured"
    else:
        return "Full health"



def play_game():
    print("Welcome to Python Adventure Quest!")
    print("Your mission is to defeat the dragon!")

    player_name = input("what is your name, adventurer? ")

    health = 100
    score = 0
    attack_power = 0
    defense_power = 0
    inventory = []

    print(f"Welcome, {player_name}! Your adventure begins now.")
    print(f"Your starting health is {health}.")
    print(f"Your current score is {score}.")
    show_status(player_name, health, score)

    if health <= 0:
        print("Game over! You have no health left.")
    elif health < 100:
        print(f"Your health is {health}.")
    else:
        print("Your health is full!")

    choice = input("Choose your adventure: 1. Enter the cave | 2. Run away: ").strip()

    while choice not in ["1", "2"]:
        print("Invalid choice! Please choose 1 or 2.")
        choice = input("Choose again: ").strip()

    if choice == "1":
        print("You enter the dark cave!")
        inventory.append("sword")
        attack_power += 50
        inventory.append("shield")
        defense_power += 20
        print(f"You found a treasure chest! You collected a sword and shield. Inventory: {inventory}")
        score += 20
        print(f"You earned 20 treasure points! Your score is now {score}.")
        print(f"Your attack power is {attack_power}.")
        print(f"Your defense power is {defense_power}.")
        show_status(player_name, health, score)
        print("A wild wolf appears!")
        wolf_health = 100
        print(f"The wolf's health is {wolf_health}.")

        while wolf_health > 0 and health > 0:
            wolf_choice = input("Do you want to attack or defend? ").strip().lower()

            while wolf_choice not in ["attack", "defend"]:
                print("Invalid choice! Choose attack or defend.")
                wolf_choice = input("Choose again: ").strip().lower()

            if wolf_choice == "attack":
                score += 10
                print("You attack the wolf!")
                wolf_health -= attack_power
                print(f"You hit the wolf for {attack_power} damage!")
                print(f"The wolf's health is now {wolf_health}.")
                print(f"You earned 10 points! Your score is now {score}.")

                if wolf_health > 0:
                    health -= 30

                    if health < 0:
                        health = 0

                    print(f"The wolf attacks you! You lost 30 health. Your health is now {health}.")
                else:
                    print("You defeated the wolf!")

            elif wolf_choice == "defend":
                score += 5
                print("You defend yourself against the wolf!")
                print(f"You earned 5 points! Your score is now {score}.")
                health -= 30 - defense_power

                if health < 0:
                    health = 0

                print(f"Your shield blocks {defense_power} damage! You lose 10 health. Your health is now {health}.")
            show_status(player_name, health, score)

        if health <= 0:
            print("GAME OVER!")
            return

        print("You survived the wolf! You continue into the forest.")
        inventory.append("potion")
        score += 10
        print(f"You earned 10 points! Your score is now {score}.")
        print(f"You found a healing potion! Your inventory: {inventory}")
        health = heal_player(health)

        inventory.remove("potion")

        print(f"You drink the healing potion! Your health is now {health}.")
        print(f"Your inventory after drinking: {inventory}")
        show_status(player_name, health, score)
        print("A mighty dragon appears!")
        dragon_health = 150
        print(f"The dragon's health is {dragon_health}.")

        while dragon_health > 0 and health > 0:
            dragon_choice = input("Do you want to attack or defend against the dragon? ").strip().lower()

            while dragon_choice not in ["attack", "defend"]:
                print("Invalid choice! Choose attack or defend.")
                dragon_choice = input("Choose again: ").strip().lower()

            if dragon_choice == "attack":
                dragon_health -= attack_power
                print("You strike the dragon with your sword!")
                print(f"You deal {attack_power} damage.")
                print(f"The dragon's health is now {dragon_health}.")

                if dragon_health > 0:
                    health -= 40

                    if health < 0:
                        health = 0

                    print(f"The dragon attacks you! You lose 40 health. Your health is now {health}.")

            elif dragon_choice == "defend":
                print("You defend yourself against the dragon!")
                health -= 40 - defense_power

                if health < 0:
                    health = 0

                print(f"The dragon attacks! Your shield blocks {defense_power} damage.")
                print(f"Your health is now {health}.")
            show_status(player_name, health, score)

        if health <= 0:
            print("GAME OVER!")
            return

        if dragon_health <= 0:
            print("VICTORY! You defeated the dragon!")


while True:
    play_game()

    play_again = input("Would you like to play again? (yes/no): ").strip().lower()

    while play_again not in ["yes", "no"]:
        print("Please enter yes or no.")
        play_again = input("Would you like to play again? (yes/no): ").strip().lower()

    if play_again == "no":
        print("Thanks for playing Python Adventure Quest!")
        break



