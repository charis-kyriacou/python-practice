while True:
    answer = input("Select an option or quit").split()

    match answer:
        case ["help"]:
            print("help \nquit \ngreet 'name' \nadd 'x' 'y' \ngo 'direction' ")
        case ["quit"] | ["exit"]:
            print("Quitting")
            break
        case ["greet", name]:
            print(f"Hello, {name}!")
        case ["add", *numbers ]:
            try:
                result = 0
                for number in numbers:
                    number = int(number)
                    result = result + number
                print(f"{result}")
            except ValueError:
                print("Can't add these")
        case ["go", ("north" | "west" | "south" | "east") as direction]:
            print(f"You walk {direction}")
        case ["go", _ ]:
            print("You can't go that way")
        case _:
            print("Unknown command.")