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

    def test_youtube_secret_names_match_workflow_and_code(self):
        workflow = Path(".github/workflows/nature-hidden-battles.yml").read_text(encoding="utf-8")
        bot = Path("nature_bot.py").read_text(encoding="utf-8")
        readme = Path("README.md").read_text(encoding="utf-8")
        for name in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
            self.assertIn(f"secrets.{name}", workflow)
            self.assertIn(f'os.environ["{name}"]', bot)
            self.assertIn(f"`{name}`", readme)
        self.assertNotIn("HPLW_YT_", workflow + bot + readme)

    def test_publishing_defaults_to_disabled(self):
        bot = Path("nature_bot.py").read_text(encoding="utf-8")
        workflow = Path(".github/workflows/nature-hidden-battles.yml").read_text(encoding="utf-8")
        self.assertIn('os.environ.get("UPLOAD", "0")', bot)
        self.assertIn("default: false", workflow)
        self.assertIn("inputs.publish && '1' || '0'", workflow)


if __name__ == "__main__":
    unittest.main()
