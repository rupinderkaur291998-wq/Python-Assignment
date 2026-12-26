from fitness_toolkit.activity_scoring import total_minutes, active_log_count
from fitness_toolkit.challenges_insight import minutes_by_challenge, completed_challenges, leaderboard

def export_summary(logs, filename, *, caps=None, goals=None, default_goal=0):
    try:
        file = open(filename, "w")

        file.write("Fitness Summary\n")
        file.write("====================\n")

        file.write("Active Logs: " + str(active_log_count(logs, caps=caps)) + "\n")
        file.write("Total Minutes: " + str(total_minutes(logs, caps=caps)) + "\n\n")

        file.write("Minutes by Challenge:\n")
        data = minutes_by_challenge(logs, caps=caps)

        for key in data:
            file.write(key + ": " + str(data[key]) + "\n")

        file.write("\nCompleted Challenges:\n")
        comp = completed_challenges(logs, caps=caps, goals=goals, default_goal=default_goal)

        for c in comp:
            file.write(c + "\n")

        file.close()

    except:
        print("Error writing file")


def display_challenge_totals(logs, *, caps=None):
    print("Challenge Totals:")

    data = minutes_by_challenge(logs, caps=caps)

    for key in data:
        print(key + ":", data[key])

    print("\nTop Participants:")

    top = leaderboard(logs, caps=caps)

    for i in range(min(3, len(top))):
        print(top[i][0], ":", top[i][1])
