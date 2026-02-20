# Welcome to the High Score Tracker

# Simply creating a new list to hold playre scores
def load_scores(file_name):
    score_data = []  # list to hold player scores
    try:
        with open(file_name, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) == 2:
                    player, value = parts
                    try:
                        value = int(value)
                        score_data.append([player, value])
                    except ValueError:
                        continue  # skip invalid score formats
    except FileNotFoundError:
        pass  # file doesn't exist yet
    return score_data

# Save scores back to the file
def save_scores(file_name, score_data):
    with open(file_name, "w") as file:
        for entry in score_data:
            file.write(f"{entry[0]},{entry[1]}\n")

# Show the available menu options
def show_menu():
    print("\n=== High Score Menu ===")
    print("1. Show High Scores")
    print("2. Add New Score")
    print("3. Search Player")
    print("4. Exit")

# Add or update a player's score
def add_new_score(score_data):
    player_name = input("Enter player name: ")
    try:
        new_score = int(input("Enter score: "))
    except ValueError:
        print("Invalid input! Score must be a number.")
        return

    updated = False
    for entry in score_data:
        if entry[0].lower() == player_name.lower():
            if new_score > entry[1]:
                entry[1] = new_score
                print("Score updated successfully!")
            else:
                print("Existing score is higher or equal. No update made.")
            updated = True
            break

    if not updated:
        score_data.append([player_name, new_score])
        print("New player added to the scoreboard!")

# Display scores in descending order
def show_all_scores(score_data):
    if not score_data:
        print("No scores found.")
        return

    sorted_scores = sorted(score_data, key=lambda x: x[1], reverse=True)
    print("\n--- High Score Table ---")
    for player in sorted_scores:
        print(f"{player[0]} - {player[1]}")

# Search for a specific player's score

def search_for_player(score_data):
    try:
        import readline  # pyreadline3 для Windows
    except ImportError:
        readline = None

    player_names = [entry[0] for entry in score_data]

    def completer(text, state):
        matches = [name for name in player_names if name.lower().startswith(text.lower())]
        if state < len(matches):
            return matches[state]
        return None

    if readline:
        readline.set_completer(completer)
        readline.parse_and_bind("tab: complete")

    target_name = input("Search for player name: ")
    found = False
    for entry in score_data:
        if entry[0].lower() == target_name.lower():
            print(f"{entry[0]} has {entry[1]} points.")
            found = True
            break
    if not found:
        print("Player not found in the records.")

    if readline:
        readline.set_completer(None)

# ...existing code...

# Main loop
def main():
    file_path = "high_scores.txt"
    score_list = load_scores(file_path)

    while True:
        show_menu()
        option = input("Select an option (1-4): ").strip()

        if option == "1":
            show_all_scores(score_list)
        elif option == "2":
            add_new_score(score_list)
            save_scores(file_path, score_list)
        elif option == "3":
            search_for_player(score_list)
        elif option == "4":
            print("Thanks for using High Score Tracker. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose 1-4.")

# Start the program
if __name__ == "__main__":
    main()

