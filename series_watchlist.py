
# My TV Series Watchlist

series_list = []

def add_series():
    name = input("Enter series name: ")
    genre = input("Enter genre: ")
    seasons = int(input("Enter number of seasons: "))
    rating = float(input("Enter your rating out of 10: "))

    series = {
        "Name": name,
        "Genre": genre,
        "Seasons": seasons,
        "Rating": rating
    }

    series_list.append(series)
    print("Series added successfully!")

def display_series():
    print("\n--- My Watched Series ---")

    for series in series_list:
        print(series)

def favourite_series():
    if series_list:
        favourite = max(series_list, key=lambda x: x["Rating"])
        print("\nMy favourite series:", favourite["Name"])
        print("Rating:", favourite["Rating"])
    else:
        print("No series added yet.")

while True:
    print("\n1. Add Series")
    print("2. View Watched Series")
    print("3. Show Favourite Series")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_series()
    elif choice == "2":
        display_series()
    elif choice == "3":
        favourite_series()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
