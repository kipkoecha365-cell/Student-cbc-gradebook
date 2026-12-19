

VALID_LEVELS = {
    "EE": "Exceedding Expectations",
    "ME": "Meeting Expectations",
    "AE": "Approaching Expectation",
    "BE": "Below Expectations"
}


def validate_performance_level(level):

    if not isinstance(level, str):
        return False

    return level.strip().upper() in VALID_LEVELS