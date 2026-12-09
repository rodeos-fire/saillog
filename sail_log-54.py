# === Stage 54: Расчёт курса ===
# Project: SailLog
"""SailLog stage 54: course calculation with leeway correction.

This module computes the actual course made good by a sailing vessel,
accounting for the lateral drift (leeway) induced by wind pressure on
the sails and hull.
"""

import math


def bearing_difference(from_bearing, to_bearing):
    """Return the shortest signed difference between two bearings.

    The result lies in the interval (-180, 180] measured in degrees,
    positive when rotating clockwise.
    """
    delta = (to_bearing - from_bearing) % 360.0
    if delta > 180.0:
        delta -= 360.0
    return delta


def normalize_bearing(bearing):
    """Wrap an arbitrary angle into the [0, 360) range."""
    return bearing % 360.0


def leeway_course(True_course, wind_bearing, wind_from_starboard, leeway_angle):
    """Return the course made good after applying leeway.

    Parameters
    ----------
    True_course : float
        The intended heading in degrees (e.g. 090.0 for due east).
    wind_bearing : float
        The direction the wind blows toward, in degrees.
    wind_from_starboard : bool
        True when the wind pushes the boat to leeward (to port),
        False when it pushes to windward (to starboard).
    leeway_angle : float
        The magnitude of the lateral drift in degrees.

    The corrected course is the true course shifted away from the wind
    by leeway_angle degrees.
    """
    if wind_from_starboard:
        return normalize_bearing(True_course - leeway_angle)
    return normalize_bearing(True_course + leeway_angle)


def course_to_wind_difference(True_course, wind_bearing):
    """Return the angle between the boat's heading and the wind.

    Positive when the wind comes from the right (starboard) side of the
    boat, negative when it comes from the left (port) side.
    """
    return bearing_difference(True_course, wind_bearing)


def windward_leeward_side(wind_from_starboard):
    """Return 'leeward' when drift is to port, 'windward' otherwise."""
    return "leeward" if wind_from_starboard else "windward"


def apply_leeway(example_course, example_wind, example_direction, example_drift):
    """Demonstrate the full leeway correction pipeline with a sample set."""
    true = normalize_bearing(example_course)
    corrected = leeway_course(true, example_wind, example_direction, example_drift)
    return true, corrected


if __name__ == "__main__":
    heading = 045.0
    wind = 315.0
    direction = True
    drift = 6.0
    print("True course :", heading)
    print("Corrected   :", leeway_course(heading, wind, direction, drift))
