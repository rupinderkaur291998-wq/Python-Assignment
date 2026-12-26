
def counted_minutes(log, *, caps=None):
    try:
        participant = log[0]
        challenge = log[1]
        category = log[2]
        duration = log[3]

        # check empty values
        if participant == "" or challenge == "" or category == "":
            return 0.0

        # convert to integer
        minutes = int(duration)

        if minutes <= 0:
            return 0.0

        # apply cap if exists
        if caps is not None:
            if category in caps:
                cap_value = caps[category]

                try:
                    cap_value = int(cap_value)

                    if cap_value < 0:
                        cap_value = 0

                    if minutes > cap_value:
                        minutes = cap_value
                except:
                    pass

        return float(minutes)

    except:
        return 0.0


def total_minutes(logs, *, caps=None):
    total = 0.0

    for log in logs:
        total = total + counted_minutes(log, caps=caps)

    return total


def active_log_count(logs, *, caps=None):
    count = 0

    for log in logs:
        if counted_minutes(log, caps=caps) > 0:
            count = count + 1

    return count


