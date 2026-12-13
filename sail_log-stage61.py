# === Stage 61: Подсказки команд ===
# Project: SailLog
import difflib


def find_typo_suggestions(name, candidates, n=3):
    """Return a list of likely-correct spellings for a mistyped command name.

    Uses difflib to match a possibly misspelled command name against a
    collection of known command names. Returns the closest matches in
    descending order of similarity, limited to ``n`` results.
    """
    suggestions = difflib.get_close_matches(name, candidates, n=n, cutoff=0.4)
    return suggestions


def suggest_command(name, known_commands):
    """Suggest corrections for a mistyped command name.

    Args:
        name: The command name as entered by the user.
        known_commands: Iterable of valid command names.

    Returns:
        A list of suggested corrections. If no close match is found,
        returns an empty list.
    """
    candidates = sorted(set(known_commands), key=len, reverse=True)
    return find_typo_suggestions(name, candidates)


if __name__ == "__main__":
    valid_commands = ["set_hoist", "furl", "douse", "reef", "trim", "haul"]
    print(suggest_command("sethoist", valid_commands))
    print(suggest_command("furl", valid_commands))
    print(suggest_command("nonexistent", valid_commands))
