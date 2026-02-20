teams = {
    "A": {"members": ["Mikasa", "Sylphiya", "Max", "Kirril", "SS"], "score": 0},
    "B": {"members": ["Yuno", "Kate", "Asta", "Emma", "Valera"], "score": 0},
    "C": {"members": ["Alex", "Mia", "Mary", "Zoe", "Ben"], "score": 0},
    "D": {"members": ["Dan", "Olivia", "Harry", "Sofia", "Jack"], "score": 0}
}

individuals = {
    "Mikasa": 0, "Sylphiya": 0, "Max": 0, "Kirril": 0, "SS": 0,
    "Yuno": 0, "Kate": 0, "Asta": 0, "Emma": 0, "Valera": 0,
    "Alex": 0, "Mia": 0, "Mary": 0, "Zoe": 0, "Ben": 0,
    "Dan": 0, "Olivia": 0, "Harry": 0, "Sofia": 0, "Jack": 0
}

def get_team_points(position):
    points_map = {1: 10, 2: 7, 3: 5, 4: 2}
    return points_map.get(position)

def get_individual_points(position):
    if position == 1:
        return 12
    elif position == 2:
        return 9
    elif position == 3:
        return 7
    elif position == 4:
        return 5
    elif position == 5:
        return 4
    elif position in [6, 7]:
        return 3
    elif position in [8, 9, 10]:
        return 2
    elif position in range(11, 16):
        return 1
    elif position in range(16, 21):
        return 0
    else:
        return None

def team_event(event_number):
    print(f"\nEvent {event_number} (TEAM EVENT)")
    used_teams = set()

    for position in range(1, 5):
        team = input(f"Enter team for position {position}: ").upper()

        if team not in teams or team in used_teams:
            print("Invalid or duplicate team try again.")
            return

        points = get_team_points(position)
        teams[team]["score"] += points
        used_teams.add(team)

        print(f"Team {team} gets {points} points")

def individual_event(event_number):
    print(f"\nEvent {event_number} (INDIVIDUAL EVENT)")
    used_names = set()

    for position in range(1, 21):
        name = input(f"Enter name for position {position}: ")

        if name not in individuals or name in used_names:
            print("Invalid or duplicate name try again.")
            return

        points = get_individual_points(position)
        individuals[name] += points
        used_names.add(name)

        print(f"{name} gets {points} points")

def show_scores():
    print("\n<<<TEAM SCOREBOARD>>>")
    for team in teams:
        print(f"Team {team}: {teams[team]['score']} points")

    print("\n<<< INDIVIDUAL SCOREBOARD >>>")
    for name in individuals:
        print(f"{name}: {individuals[name]} points")

def single_event_mode():
    print("\nChoose event type:")
    print("1. Team Event")
    print("2. Individual Event")
    event_type = input("Choose: ")

    if event_type == "1":
        team_event(1)
    elif event_type == "2":
        individual_event(1)
    else:
        print("Invalid choice")

    show_scores()

def full_tournament_mode():
    for event in range(1, 6):
        print(f"\nEvent {event}")
        print("1. Team Event")
        print("2. Individual Event")
        event_type = input("Choose event type: ")

        if event_type == "1":
            team_event(event)
        elif event_type == "2":
            individual_event(event)
        else:
            print("Invalid choice skipping event")

    show_scores()

while True:
    print("\n<<< TOURNAMENT SYSTEM >>>")
    print("1. Enter ONE event only")
    print("2. Enter FULL tournament (5 events)")
    print("3. Show Scores")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        single_event_mode()
    elif choice == "2":
        full_tournament_mode()
    elif choice == "3":
        show_scores()
    elif choice == "4":
        break
    else:
        print("Invalid choice")