enter_character = input("Enter the character: ").lower()

match enter_character:
    case "warrior": print("Attacking with sword!")
    case "mage": print("attacking with magic spell!")
    case "archer": print("Shooting from bow!")
    case "healer": print("healed teammates!")
    case _: print("Error")