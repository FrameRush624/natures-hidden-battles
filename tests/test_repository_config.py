import json
import unittest
from pathlib import Path


class RepositoryConfigTests(unittest.TestCase):
    def test_hidden_places_strategy_is_english(self):
        data = json.loads(
            Path("channels/hidden_places_lost_worlds/channel_strategy.json").read_text(encoding="utf-8")
        )
        self.assertEqual(data["language"], "en")
        self.assertEqual(data["channel"], "Hidden Places & Lost Worlds")
        self.assertGreaterEqual(len(data["pillars"]), 5)
        self.assertTrue(any("real" in rule.lower() for rule in data["editorial_rules"]))

    def test_new_channel_state_starts_independently(self):
        data = json.loads(
            Path("channels/hidden_places_lost_worlds/state.json").read_text(encoding="utf-8")
        )
        self.assertEqual(data["episode"], 0)
        self.assertEqual(data["history"], [])
        self.assertEqual(data["used_clips"], [])

    def test_original_wildlife_history_is_preserved(self):
        data = json.loads(
            Path("channels/natures_hidden_battles/state.json").read_text(encoding="utf-8")
        )
        self.assertGreaterEqual(data["episode"], 1)
        self.assertTrue(data["history"])
        self.assertTrue(any(item.get("video_id") == "cgV9xrkdIdw" for item in data["history"]))


if __name__ == "__main__":
    unittest.main()
