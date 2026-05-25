import json
import os


class GameEngine:
    def __init__(self):
        self.save_file = "save.json"
        # Base state
        self.data = {
            "xp": 0,
            "level": 1,
            "gold": 0,
            "epic_quests_completed": 0,
            "prestige_count": 0
        }
        self.load_data()

    def load_data(self):
        if os.path.exists(self.save_file):
            with open(self.save_file, "r") as f:
                self.data = json.load(f)

    def save_data(self):
        with open(self.save_file, "w") as f:
            json.dump(self.data, f)

    def complete_quest(self, difficulty):
        # Calculate XP with Prestige Multiplier (10% bonus per prestige rank)
        multiplier = 1 + (self.data["prestige_count"] * 0.10)

        xp_gain = {"Easy": 10, "Medium": 25, "Hard": 50, "Epic": 100}[difficulty]
        self.data["xp"] += int(xp_gain * multiplier)

        if difficulty == "Epic":
            self.data["epic_quests_completed"] += 1

        self.data["level"] = (self.data["xp"] // 100) + 1
        self.save_data()

    def attempt_prestige(self):
        # Only allow prestige if 10 Epic quests are done
        if self.data["epic_quests_completed"] >= 10:
            self.data["prestige_count"] += 1
            # Reset progress, keep prestige
            self.data["xp"] = 0
            self.data["gold"] = 0
            self.data["level"] = 1
            self.data["epic_quests_completed"] = 0
            self.save_data()
            return True
        return False