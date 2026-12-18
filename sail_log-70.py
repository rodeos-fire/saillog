# === Stage 70: Тесты основных операций ===
# Project: SailLog
import unittest

from saillog.boat import Boat
from saillog.route import Route
from saillog.wind import Wind
from saillog.crew import Crew
from saillog.sail import Sail
from saillog.trip import Trip


class TripTestCase(unittest.TestCase):
    def setUp(self):
        self.boat = Boat("SailLog", hull_type="fiberglass")
        self.route = Route("A", "B")
        self.wind = Wind(
            direction=270,
            speed=12,
            gust_speed=18,
            type="moderate",
            state="fair",
        )
        self.trip = Trip(
            boat=self.boat,
            route=self.route,
            wind=self.wind,
            date="2024-06-01",
        )
        self.crew = Crew(
            name="Alice",
            role="skipper",
            weight=70,
        )
        self.trip.add_crew(self.crew)
        self.sail = Sail("mainsail")
        self.trip.add_sail(self.sail)

    def test_trip_creation(self):
        self.assertEqual(self.trip.boat.name, "SailLog")
        self.assertEqual(self.trip.route.id, "A")
        self.assertEqual(self.trip.wind.direction, 270)
        self.assertEqual(self.trip.date, "2024-06-01")

    def test_trip_has_crew(self):
        self.assertEqual(len(self.trip.crews), 1)
        self.assertEqual(self.trip.crews[0].name, "Alice")
        self.assertTrue(self.trip.crews[0].is_skipper)

    def test_trip_has_sail(self):
        self.assertEqual(len(self.trip.sails), 1)
        self.assertEqual(self.trip.sails[0].name, "mainsail")

    def test_add_crew(self):
        new_crew = Crew(name="Bob", role="crew", weight=80)
        self.trip.add_crew(new_crew)
        names = [c.name for c in self.trip.crews]
        self.assertIn("Bob", names)
        self.assertEqual(len(self.trip.crews), 2)

    def test_remove_crew(self):
        self.trip.remove_crew(self.crew)
        self.assertEqual(len(self.trip.crews), 0)

    def test_add_sail(self):
        jib = Sail("jib")
        self.trip.add_sail(jib)
        sail_names = [s.name for s in self.trip.sails]
        self.assertIn("jib", sail_names)

    def test_remove_sail(self):
        self.trip.remove_sail(self.sail)
        self.assertEqual(len(self.trip.sails), 0)

    def test_wind_speed_range(self):
        self.assertGreaterEqual(self.trip.wind.speed, 0)
        self.assertLessEqual(self.trip.wind.gust_speed, 30)

    def test_trip_date_format(self):
        self.assertRegex(self.trip.date, r"^\d{4}-\d{2}-\d{2}$")

    def test_trip_repr(self):
        self.assertIn("SailLog", repr(self.trip))
        self.assertIn("2024-06-01", repr(self.trip))

    def test_trip_str(self):
        self.assertIsInstance(self.trip.__str__(), str)
        self.assertTrue(len(self.trip.__str__()) > 0)

    def test_trip_equipments(self):
        self.assertIn("crew", self.trip.equipments)
        self.assertIn("sail", self.trip.equipments)

    def test_trip_wind_type(self):
        self.assertIn(self.trip.wind.type, ["light", "moderate", "strong"])

    def test_trip_wind_state(self):
        self.assertIn(self.trip.wind.state, ["fair", "poor", "calm"])


if __name__ == "__main__":
    unittest.main()
