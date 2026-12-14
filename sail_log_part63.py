# === Stage 63: Алиасы команд ===
# Project: SailLog
# SailLog - Team aliases and user abbreviations module
# Stage 63 of 85: implements team alias and user abbreviation support

from collections import OrderedDict


class TeamAlias:
    """Represents a user-defined alias pointing to a sailing team."""

    def __init__(self, name, team_id, description=""):
        self.name = name
        self.team_id = team_id
        self.description = description

    def __repr__(self):
        return f"TeamAlias({self.name!r}, {self.team_id!r})"


class UserAbbreviation:
    """Represents a user-defined abbreviation for a sailor."""

    def __init__(self, abbr, full_name, description=""):
        self.abbr = abbr
        self.full_name = full_name
        self.description = description

    def __repr__(self):
        return f"UserAbbreviation({self.abbr!r}, {self.full_name!r})"


class AliasBook:
    """Manages team aliases and user abbreviations for SailLog."""

    def __init__(self):
        self._team_aliases = OrderedDict()
        self._user_abbreviations = OrderedDict()

    def add_team_alias(self, name, team_id, description=""):
        if name in self._team_aliases:
            return False
        self._team_aliases[name] = TeamAlias(name, team_id, description)
        return True

    def get_team_alias(self, name):
        return self._team_aliases.get(name)

    def remove_team_alias(self, name):
        return self._team_aliases.pop(name, None)

    def list_team_aliases(self):
        return list(self._team_aliases.values())

    def add_user_abbreviation(self, abbr, full_name, description=""):
        if abbr in self._user_abbreviations:
            return False
        self._user_abbreviations[abbr] = UserAbbreviation(abbr, full_name, description)
        return True

    def get_user_abbreviation(self, abbr):
        return self._user_abbreviations.get(abbr)

    def remove_user_abbreviation(self, abbr):
        return self._user_abbreviations.pop(abbr, None)

    def list_user_abbreviations(self):
        return list(self._user_abbreviations.values())

    def expand_abbreviation(self, abbr):
        """Return the full name for an abbreviation or the abbreviation itself."""
        result = self._user_abbreviations.get(abbr)
        return result.full_name if result else abbr

    def expand_team_alias(self, name):
        """Return the team id for an alias or None if not found."""
        result = self._team_aliases.get(name)
        return result.team_id if result else None
