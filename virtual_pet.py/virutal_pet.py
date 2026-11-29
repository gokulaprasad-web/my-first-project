
print("========================================")
print("       VIRTUAL PET SIMULATOR 🐶🐱🐰")
print("========================================")

pet_name = input("What is your pet's name?: ")

print(f"Congratulations! You adopted {pet_name}! 🎉")

hunger = 80
happiness = 80
energy = 80


# PET MOOD SYSTEM
def check_mood():

    if hunger < 30:
        print("Mood: Hungry 🥺")

    elif energy < 30:
        print("Mood: Sleepy 😴")

    elif happiness < 30:
        print("Mood: Sad 😢")

    elif hunger > 60 and happiness > 60 and energy > 60:
        print("Mood: Happy 🥰")

    else:
        print("Mood: Normal 🙂")


# GAME LOOP
while True:

    print("\n========= PET MENU 📃 =========")
    print("1. Feed 🍖")
    print("2. Play ⚽")
    print("3. Sleep 😴")
    print("4. Pet Status 📊")
    print("5. Exit 👋")

    choice = input("Choose an action: ")

    if choice == "5":
        print("Thanks for playing! Goodbye! 👋")
        break

    elif choice == "1":

        hunger += 10
        happiness -= 5

        print(f"{pet_name} enjoyed the food! 😋")

    elif choice == "2":

        happiness += 10
        energy -= 5

        print(f"{pet_name} is playing happily! ⚽")

    elif choice == "3":

        energy += 10
        hunger -= 5

        print(f"{pet_name} is sleeping! 💤")

    elif choice == "4":

        print(f"\n{pet_name}'s Status 📊")

        print(f"Hunger: {hunger}% 🍖")
        print(f"Happiness: {happiness}% ❤️")
        print(f"Energy: {energy}% ⚡")

        check_mood()
        continue

    else:
        print("Invalid choice! Try again.")
        continue

    # AUTOMATIC CHANGES AFTER AN ACTION
    hunger -= 5
    energy -= 2

    # LIMIT ATTRIBUTES BETWEEN 0 AND 100
    hunger = max(0, min(100, hunger))
    happiness = max(0, min(100, happiness))
    energy = max(0, min(100, energy))

    # DISPLAY CURRENT MOOD
    check_mood()

    print("\nUpdated Pet Status:")
    print(f"Hunger: {hunger}%")
    print(f"Happiness: {happiness}%")
    print(f"Energy: {energy}%")
