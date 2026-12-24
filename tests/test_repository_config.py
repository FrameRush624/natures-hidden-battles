import json
import unittest
from pathlib import Path

class RepositoryConfigTests(unittest.TestCase):
    def test_strategy_is_english(self):
        data = json.loads(Path("channels/natures_hidden_battles/channel_strategy.json").read_text(encoding="utf-8"))
        self.assertEqual(data["language"], "en")
        self.assertEqual(data["channel"], "Nature's Hidden Battles")

    def test_state_is_independent_and_empty(self):
        data = json.loads(Path("channels/natures_hidden_battles/state.json").read_text(encoding="utf-8"))
        self.assertEqual(data["episode"], 0)
        self.assertEqual(data["history"], [])
        self.assertEqual(data["used_clips"], [])

if __name__ == "__main__":
    unittest.main()
