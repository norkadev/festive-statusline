from themes import christmas, default, epiphany, new_year


EXACT = {(1, 1): new_year, (1, 6): epiphany}


def get_theme(date):
    exact = EXACT.get((date.month, date.day))
    if exact is not None:
        return exact
    if date.month == 12:
        return christmas
    return default
