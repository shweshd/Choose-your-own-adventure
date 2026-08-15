name = input("Type your name: ")
print("Hello!!!", name, "Welcome to this adventure! 🗺️")


answer = input(
    "You reach a road and it splits into two ways.🛣️\n"
    "LEFT takes you into a creepy forest🌲, while RIGHT takes you to an old bridge.🌉\n"
    "Which way do you want to go? (left🌲/right🌉): "
).lower()


# LEFT PATH
if answer == "left":

    print("\n You walk into the forest and hear a river nearby.")

    answer = input(
        "The river🌊 looks pretty deep. Do you want to SWIM🏊 across or WALK🚶🏻‍➡️ around it?\n"
        "Type(Swim🏊/Walk🚶🏻‍➡️): "
    ).lower()

    if answer == "swim":
        print("\n You jump into the river🌊, but an alligator🐊 suddenly attacks you!")
        print("GAME OVER. 💀")

    elif answer == "walk":

        print("\nYou walk around the river🌊 and find a small cave hidden behind some trees🪨.")

        answer = input(
            "The cave has two entrances. One has TORCHES🔥, the other is completely DARK🌑.\n"
            "Which one do you choose? (torches🔥/dark🌑): "
        ).lower()

        if answer == "torches":
            print("\n You follow the torches and find a chest full of gold!💰 ")
            print("You found the treasure! YOU WIN!🏆🎉 ")

        elif answer == "dark":
            print("\n You walk into the dark tunnel...🌑𓉸")
            print("You hear something growling behind you. Maybe you shouldn't have gone in.👹")
            print(" You lost into the Hell, GAME OVER.💀")

        else:
            print("\n That's not a valid choice. GAME OVER.❌💀")

    else:
        print("\n That's not a valid choice. GAME OVER.❌💀")


# RIGHT PATH
elif answer == "right":

    print("\n You reach an old wooden bridge over a huge canyon.🌉🏔️")

    answer = input(
        "There's a stranger🧔 waiting on the other side. Do you TRUST him or GO BACK?↩️ \n"
        "Type(Trust/Back): "
    ).lower()

    if answer == "back":

        print("\nYou decide to turn back.↩️")
        print("But suddenly, the bridge breaks! You barely make it out alive.💥")
        print("The treasure is gone. GAME OVER.💀")

    elif answer == "trust":

        print("\nThe stranger smiles and shows you a secret entrance inside the mountain.🤝⛰️")
        print("You walk inside and find three strange doors.🚪")

        answer = input(
            "One has a CROWN👑, one has a SWORD⚔️, and one has an EYE👁️.\n"
            "Which one do you choose? (crown/sword/eye): "
        ).lower()

        if answer == "crown":

            print("\nYou open the crown door and find a room packed with gold and diamonds!👑💰💎")
            print("You found the Lost Treasure! YOU WIN!🏆🎉")

        elif answer == "sword":

            print("\nYou open the sword door and find an ancient library full of lost knowledge.⚔️📚")
            print("Turns out the real treasure was knowledge all along!🧠")
            print("YOU WIN! 🏆🎉")

        elif answer == "eye":

            print("\nYou open the eye door... 👁️")
            print("Two glowing eyes appear in the darkness. 😨")
            print("Oh no! You just woke up the Guardian! 👹")
            print("GAME OVER. 💀")

        else:
            print("\nThat's not a valid choice. GAME OVER. ❌💀")

    else:
        print("\nThat's not a valid choice. GAME OVER. ❌💀")


# INVALID FIRST CHOICE
else:

    print("\nYou can't decide where to go... 🤔")
    print("Suddenly, your map disappears! 🗺️💨")
    print("Well, I guess that's the end of your adventure. GAME OVER. 💀")


print(f"\nThanks for playing, {name}! 👋🎮")