def barrer(texte):
    # Ajoute une barre (strikethrough) sur chaque caractère
    return "".join(c + "\u0336" for c in texte)


def generate_yahtzee_grid(user_grid):
    # Mapping key -> (display name, points)
    upper_section = {
        "aces": ("Aces", "1 pt"),
        "twoos": ("Twos", "2 pts"),
        "threes": ("Threes", "3 pts"),
        "fours": ("Fours", "4 pts"),
        "fives": ("Fives", "5 pts"),
        "sixes": ("Sixes", "6 pts"),
    }

    lower_section = {
        "3 of a kind": ("3 of a Kind", "Sum of dice"),
        "4 of a kind": ("4 of a Kind", "Sum of dice"),
        "full house": ("Full House", "25 pts"),
        "small straight": ("Small Straight", "30 pts"),
        "large straight": ("Large Straight", "40 pts"),
        "yathzee": ("Yahtzee", "50 pts"),
        "chance": ("Chance", "Sum of dice"),
    }

    category_width = 20
    points_width = 13
    score_width = 7

    def sep(char_left, char_mid1, char_mid2, char_right):
        return (char_left + "═" * category_width + char_mid1
                + "═" * points_width + char_mid2 + "═" * score_width + char_right)

    def row(text, points="", mark=""):
        return ("║" + text.ljust(category_width) + "║"
                + points.center(points_width) + "║" + mark.center(score_width) + "║")

    def get_mark(user_grid, key):
        val = user_grid.get(key, False)
        if val is None:
            return barrer("X")  # figure barrée
        return "X" if val else " "

    lines = []
    lines.append(sep("╔", "╦", "╦", "╗"))
    lines.append(row("CATEGORY", "POINTS", "SCORE"))
    lines.append(sep("╠", "╬", "╬", "╣"))

    # Upper section
    for key, (name, points) in upper_section.items():
        lines.append(row(name, points, get_mark(user_grid, key)))

    lines.append(sep("╠", "╬", "╬", "╣"))
    lines.append(row("TOTAL SCORE"))
    lines.append(row("BONUS (if ≥63)", "35 pts"))
    lines.append(row("UPPER TOTAL"))
    lines.append(sep("╠", "╬", "╬", "╣"))

    # Lower section
    for key, (name, points) in lower_section.items():
        lines.append(row(name, points, get_mark(user_grid, key)))

    lines.append(sep("╠", "╬", "╬", "╣"))
    lines.append(row("LOWER TOTAL"))
    lines.append(row("UPPER TOTAL"))
    lines.append(row("COMBINED TOTAL"))
    lines.append(sep("╚", "╩", "╩", "╝"))

    return "\n".join(lines)
