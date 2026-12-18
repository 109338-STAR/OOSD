'''
***************
Class ConnectionModule Implemented by Sabrina Sara binti Danial Tony (108501)
***************
'''
from datetime import date
from data_manager import DataManager
from wellness_module import WellnessModule

MOODS = {"exhausted": 30, "lonely": 40, "normal": 70, "energized": 100}


class ConnectionModule(WellnessModule):
    def __init__(self, dataManager: DataManager):
        super().__init__("module4_social", dataManager)
        data = self.loadModuleData()
        self.setScore(data.get("score", 0.0))
        self.__currentMood = data.get("currentMood", "")
        self.__friendContacts = data.get("friendContacts", [])
        self.__socialEngagementScore = data.get("socialEngagementScore", 0.0)
        self.__mentalWellBeingScore = data.get("mentalWellBeingScore", 0.0)
        self.__outingIdeas = ["Study at the library", "Fast park walk",
                              "Inexpensive local cafe"]
        self.__plannedActivities = data.get("plannedActivities", [])

    def recordMood(self, mood: str) -> None:
        if mood not in MOODS:
            print("Unknown mood.")
            return
        self.__currentMood = mood
        self.__mentalWellBeingScore = MOODS[mood]
        print(self.checkSocialBattery(mood))
        print(self.recommendActivityBasedOnMood(mood))

    def addFriendContact(self, name: str, intervalDays: int) -> None:
        if not self.validateEntry({"name": name}) or intervalDays <= 0:
            print("Invalid name or interval.")
            return
        self.__friendContacts.append({"name": name, "interval": intervalDays,
                                      "lastContact": date.today().isoformat()})
        print(f"Added {name}.")

    def modifyFriendContact(self, index: int, newIntervalDays: int) -> None:
        if 0 <= index < len(self.__friendContacts) and newIntervalDays > 0:
            self.__friendContacts[index]["interval"] = newIntervalDays
            print("Updated.")
        else:
            print("Invalid number.")

    def deleteFriendContact(self, index: int) -> None:
        if 0 <= index < len(self.__friendContacts):
            print(f"Deleted {self.__friendContacts.pop(index)['name']}.")
        else:
            print("Invalid number.")

    def checkSocialBattery(self, mood: str) -> str:
        level = {"exhausted": "Low", "lonely": "Low",
                 "normal": "Medium", "energized": "High"}
        return f"Social battery: {level.get(mood, 'Unknown')}"

    def recommendActivityBasedOnMood(self, mood: str) -> str:
        ideas = {"exhausted": "Virtual check-in with a friend",
                 "lonely": "Quick 15-minute walk with a friend",
                 "normal": "Study together at a library",
                 "energized": "Go out for dinner or a social event"}
        return ideas.get(mood, "Record your mood first.")

    def checkLostTouchFriends(self) -> list:
        today = date.today()
        return [f["name"] for f in self.__friendContacts
                if (today - date.fromisoformat(f["lastContact"])).days
                > f["interval"]]

    def recordFriendContact(self, name: str, contactDate: str) -> None:
        try:
            if date.fromisoformat(contactDate) > date.today():
                raise ValueError
        except ValueError:
            print("Use a past or current date as YYYY-MM-DD.")
            return
        for friend in self.__friendContacts:
            if friend["name"].lower() == name.lower():
                friend["lastContact"] = contactDate
                print("Recorded.")
                return
        print("Friend not found.")

    # Overload: Python does this with an optional parameter
    def planSocialActivity(self, activity: str, date: str,
                           budget: float = None) -> None:
        if not self.validateEntry({"activity": activity, "date": date}):
            print("Activity and date are required.")
            return
        plan = {"activity": activity, "date": date}
        if budget is not None:
            plan["budget"] = budget
        self.__plannedActivities.append(plan)
        print(f"Planned: {plan}")

    def generateOutingIdeas(self) -> list:
        return list(self.__outingIdeas)

    def calculateScore(self) -> float:
        total = len(self.__friendContacts)
        onTrack = total - len(self.checkLostTouchFriends())
        self.__socialEngagementScore = 100 * onTrack / total if total else 0.0
        self.setScore(round((self.__socialEngagementScore
                             + self.__mentalWellBeingScore) / 2, 1))
        return self.getScore()

    def generateRecommendation(self) -> str:
        sleep = self._dataManager.getModuleData("module2_sleep").get("score", 0)
        if 0 < sleep < 50:   # 0 means no sleep data yet
            return "You slept poorly. Try a short virtual check-in."
        lost = self.checkLostTouchFriends()
        if lost:
            return "Reach out to: " + ", ".join(lost)
        return self.recommendActivityBasedOnMood(self.__currentMood)

    # Override: the parent version only saves the score
    def saveModuleData(self, data: dict) -> bool:
        return self._dataManager.saveData(
            self._moduleName, {"score": self.getScore(), **data})

    def __save(self):
        self.calculateScore()
        self.saveModuleData({
            "currentMood": self.__currentMood,
            "friendContacts": self.__friendContacts,
            "socialEngagementScore": self.__socialEngagementScore,
            "mentalWellBeingScore": self.__mentalWellBeingScore,
            "plannedActivities": self.__plannedActivities})

    def displayMenu(self) -> None:
        while True:
            print("\n--- Bond & Connect Menu ---")
            print("1. Record mood\n2. Add friend\n3. Change interval\n"
                  "4. Delete friend\n5. Record contact\n6. Plan activity\n"
                  "7. Outing ideas\n8. Score and advice\n0. Back")
            choice = input("Choose: ").strip()
            try:
                if choice == "1":
                    self.recordMood(input(f"Mood {list(MOODS)}: ").lower())
                elif choice == "2":
                    self.addFriendContact(input("Name: ").strip(),
                                          int(input("Every how many days? ")))
                elif choice in ("3", "4"):
                    for number, f in enumerate(self.__friendContacts, 1):
                        print(f"{number}. {f['name']} ({f['interval']} days)")
                    index = int(input("Friend number: ")) - 1
                    if choice == "3":
                        self.modifyFriendContact(index, int(input("Days: ")))
                    else:
                        self.deleteFriendContact(index)
                elif choice == "5":
                    self.recordFriendContact(input("Name: "),
                                             input("Date (YYYY-MM-DD): "))
                elif choice == "6":
                    activity, when = input("Activity: "), input("Date: ")
                    budget = input("Budget RM (Enter to skip): ")
                    if budget:
                        self.planSocialActivity(activity, when, float(budget))
                    else:
                        self.planSocialActivity(activity, when)
                elif choice == "7":
                    print(*self.generateOutingIdeas(), sep="\n")
                elif choice == "8":
                    print("Score:", self.calculateScore())
                    print(self.generateRecommendation())
                elif choice == "0":
                    self.__save()
                    return
                else:
                    print("Invalid choice.")
                    continue
                self.__save()
            except ValueError:
                print("Please enter a number.")


if __name__ == "__main__":
    ConnectionModule(DataManager()).displayMenu()
