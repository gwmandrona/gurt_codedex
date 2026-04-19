print("Welcome to the Terminal Adventure Game!")
print("You are about to embark on a perilous journey. Choose your class wisely.")

# Choose class
while True:
    class_choice = input("Do you want to be a Warrior or an Archer? ").strip().lower()
    if class_choice == "warrior":
        print("You have chosen the path of the Warrior, strong and brave with a mighty sword.")
        break
    elif class_choice == "archer":
        print("You have chosen the path of the Archer, swift and precise with a bow and arrow.")
        break
    else:
        print("Invalid choice. Please choose Warrior or Archer.")

# Choose direction based on class
if class_choice == "warrior":
    print("As a Warrior, you can head North to the dark Forest or East to the mysterious Cave.")
    while True:
        direction = input("Which direction do you choose? (North or East) ").strip().lower()
        if direction == "north":
            location = "Forest"
            monster = "zombie"
            print("You venture North into the dense, eerie Forest. The trees whisper secrets, and danger lurks.")
            break
        elif direction == "east":
            location = "Cave"
            monster = "vampire"
            print("You head East into the shadowy Cave. Stalactites hang like fangs, and an ancient chill fills the air.")
            break
        else:
            print("Invalid direction. Choose North or East.")
else:  # archer
    print("As an Archer, you can head West to the towering Mountain or South to the murky Swamp.")
    while True:
        direction = input("Which direction do you choose? (West or South) ").strip().lower()
        if direction == "west":
            location = "Mountain"
            monster = "zombie"
            print("You travel West to the rugged Mountain. Peaks pierce the sky, and the wind carries ominous howls.")
            break
        elif direction == "south":
            location = "Swamp"
            monster = "vampire"
            print("You journey South into the treacherous Swamp. Mud sucks at your boots, and fog hides unseen threats.")
            break
        else:
            print("Invalid direction. Choose West or South.")

# Encounter monster
print(f"Suddenly, a {monster} emerges from the shadows, eyes glowing with hunger!")
print(f"You must act quickly. As a {class_choice}, you prepare to attack.")

# Choose attack
while True:
    attack = input("Do you attack the head or the heart? ").strip().lower()
    if attack == "head":
        if monster == "zombie":
            print("You strike the zombie's head with precision. It crumples to the ground, defeated. Victory is yours!")
        else:
            print("Your attack on the vampire's head does nothing. It lunges and drains your life force. You have perished.")
    elif attack == "heart":
        if monster == "vampire":
            print("You pierce the vampire's heart with a fatal blow. It disintegrates into ash. Victory is yours!")
        else:
            print("Striking the zombie's heart only angers it further. It overpowers you. You have perished.")
    else:
        print("Invalid choice. Choose head or heart.")
        continue
    break