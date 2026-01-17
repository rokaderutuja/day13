day = input("Enter a day: ")

match day:
    case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
        print("It is a weekday")
    case "saturday" | "sunday":
        print("It is a weekend")
    case _:
        print("Invalid day")
