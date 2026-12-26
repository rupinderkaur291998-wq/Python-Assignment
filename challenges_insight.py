from fitness_toolkit.activity_scoring import *
def minutes_by_challenge(logs, *, caps=None):
    result = {}

    for log in logs:
        try:
            challenge = log[1]
            minutes = counted_minutes(log, caps=caps)

            if minutes > 0:
                if challenge in result:
                    result[challenge] = result[challenge] + minutes
                else:
                    result[challenge] = minutes
        except:
            pass

    return result


def completed_challenges(logs, *, caps=None, goals=None, default_goal=0):
    totals = minutes_by_challenge(logs, caps=caps)
    completed = []
    checked = []

    for log in logs:
        challenge = log[1]

        if challenge in checked:
            continue

        checked.append(challenge)

        total = totals.get(challenge, 0)

        goal = default_goal

        if goals is not None:
            if challenge in goals:
                goal = goals[challenge]

        try:
            goal = float(goal)
            if goal < 0:
                goal = 0.0
        except:
            goal = 0.0

        if total > 0 and total >= goal:
            completed.append(challenge)

    return completed


def leaderboard(logs, *, caps=None):
    totals = {}
    order = []

    for log in logs:
        try:
            name = log[0]
            minutes = counted_minutes(log, caps=caps)

            if minutes > 0:
                if name not in totals:
                    totals[name] = 0
                    order.append(name)

                totals[name] = totals[name] + minutes
        except:
            pass

    result = list(totals.items())

    result.sort(key=lambda x: x[1], reverse=True)
    return result

