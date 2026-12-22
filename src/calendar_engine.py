from calendar import isleap

from themes import (april_fools, christmas, dead, default, earth, epiphany,
                    halloween, may_fifth, may_fourth, new_year, new_year_eve,
                    patrick, pi_day, programmer, valentine)


EXACT = {
    (1, 1): new_year, (1, 6): epiphany, (2, 14): valentine,
    (3, 14): pi_day, (3, 17): patrick, (4, 1): april_fools,
    (4, 22): earth, (5, 4): may_fourth, (5, 5): may_fifth,
    (10, 31): halloween, (11, 2): dead, (12, 31): new_year_eve,
}


THEMES = {theme.__name__.split(".")[-1]: theme
          for theme in (*EXACT.values(), christmas, programmer, default)}


def get_theme(date, theme="auto", disabled=()):
    if theme in THEMES:
        return THEMES[theme]
    scheduled = scheduled_theme(date)
    return default if scheduled.__name__.split(".")[-1] in disabled else scheduled


def scheduled_theme(date):
    if date.month == 9 and date.day == (12 if isleap(date.year) else 13):
        return programmer
    exact = EXACT.get((date.month, date.day))
    if exact is not None:
        return exact
    if date.month == 12:
        return christmas
    return default
