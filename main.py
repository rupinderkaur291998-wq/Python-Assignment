# Tester script for fitness_toolkit
# You can change this file as you wish. You need to import the 
# functions from the fitness_toolkit package as you implmenet them.

def main():
    logs = [
        ("Maya", "April Endurance", "Cycling", 80),
        ("Noah", "Core Builder", "Yoga", 50),  # capped to 45
        ("Liam", "April Endurance", "Running", 30),
        ("Maya", "Core Builder", "Strength", 40),
        ("", "Core Builder", "Running", 20),  # invalid participant
    ]

    caps = {"Running": 60, "Cycling": 90, "Yoga": 45, "Strength": 50}
    goals = {"April Endurance": 120, "Core Builder": 80}

    print("=== FITNESS CHALLENGE TRACKER DEMO ===\n")

    print("1) counted_minutes")
    print("  ", counted_minutes(logs[0], caps=caps))
    print()

    print("2) total_minutes")
    print("  ", total_minutes(logs, caps=caps))
    print()

    print("3) active_log_count")
    print("  ", active_log_count(logs, caps=caps))
    print()

    print("4) minutes_by_challenge")
    print("  ", minutes_by_challenge(logs, caps=caps))
    print()

    print("5) completed_challenges")
    print("  ", completed_challenges(logs, caps=caps, goals=goals))
    print()

    print("6) leaderboard")
    print("  ", leaderboard(logs, caps=caps))
    print()

    print("7) display_challenge_totals")
    display_challenge_totals(logs, caps=caps)
    print()

    print("8) export_summary")
    export_summary(logs, "fitness_summary.txt", caps=caps, goals=goals)
    print("   Wrote fitness_summary.txt")
    print()

    print("=== DONE ===")


if __name__ == "__main__":
    main()
