
from datetime import datetime
from wellness_module import WellnessModule
from data_manager import DataManager


class MovementModule(WellnessModule):

    """
    Module 3: Rise & Active
    Manages physical activities, movement breaks,
    adaptive workouts and Vitality Points.
    """

    def __init__(self, dataManager: DataManager):
        super().__init__("module3_movement", dataManager)

        # Attributes based on UML
        self.__activityRecords: list = []
        self.__dailySteps: int = 0
        self.__activeMinutes: int = 0
        self.__breaksCompleted: int = 0
        self.__vitalityPoints: int = 0
        self.__breakCompliance: float = 0.0

        # Load previously saved movement data
        saved = self.loadModuleData()

        if saved:
            self.__activityRecords = saved.get("activityRecords", [])
            self.__dailySteps = saved.get("dailySteps", 0)
            self.__activeMinutes = saved.get("activeMinutes", 0)
            self.__breaksCompleted = saved.get("breaksCompleted", 0)
            self.__vitalityPoints = saved.get("vitalityPoints", 0)
            self.__breakCompliance = saved.get("breakCompliance", 0.0)

            self.setScore(saved.get("score", 0.0))

    # Save Movement Data
    def saveModuleData(self) -> None:

        payload = {
            "activityRecords": self.__activityRecords,
            "dailySteps": self.__dailySteps,
            "activeMinutes": self.__activeMinutes,
            "breaksCompleted": self.__breaksCompleted,
            "vitalityPoints": self.__vitalityPoints,
            "breakCompliance": self.__breakCompliance,
            "score": self.getScore()
        }

        self._dataManager.saveData(self._moduleName, payload)

    # Display Movement Menu
    def displayMenu(self):

        print("\n================================")
        print("       RISE & ACTIVE")
        print("       MOVEMENT MODULE")
        print("================================")
        print("1. Add Activity")
        print("2. Modify Activity")
        print("3. Delete Activity")
        print("4. Generate Movement Break")
        print("5. Recommend Workout")
        print("6. Log Movement")
        print("7. Exit")
        print("================================")

    # Add Activity
    def addActivity(self, activityType: str, durationMins: int):

        if not activityType.strip():
            print("Activity type cannot be empty.")
            return

        if durationMins <= 0:
            print("Duration must be greater than zero.")
            return

        activity = {
            "activityType": activityType,
            "durationMins": durationMins,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        self.__activityRecords.append(activity)

        self.saveModuleData()

        print("Activity added successfully!")

    # Modify Activity
    def modifyActivity(self, index: int, newType: str, newDurationMins: int):

        if index < 0 or index >= len(self.__activityRecords):
            print("Invalid activity index.")
            return

        if not newType.strip():
            print("Activity type cannot be empty.")
            return

        if newDurationMins <= 0:
            print("Duration must be greater than zero.")
            return

        self.__activityRecords[index]["activityType"] = newType
        self.__activityRecords[index]["durationMins"] = newDurationMins

        self.saveModuleData()

        print("Activity updated successfully!")

    # Delete Activity
    def deleteActivity(self, index: int):

        if index < 0 or index >= len(self.__activityRecords):
            print("Invalid activity index.")
            return

        deletedActivity = self.__activityRecords.pop(index)

        self.saveModuleData()

        print(f"{deletedActivity['activityType']} deleted successfully!")

    # Generate Movement Break
    def generateMovementBreak(self, durationMins: int):

        if durationMins < 3 or durationMins > 5:
            print("Movement breaks must be between 3 and 5 minutes.")
            return

        activities = [
            "Desk stretches",
            "Desk push-ups",
            "Walking around",
            "Shoulder rolls",
            "Standing leg stretches"
        ]

        print(f"\nYour {durationMins}-minute movement break:")

        for activity in activities:
            print("- " + activity)

        print("\nTake a short break and stay active!")

    # Recommend Workout
    def recommendWorkout(self, sleepScore: float, foodScore: float, equipment=None):

        if sleepScore < 5 or foodScore < 5:
            print("\nRecommended Workout:")
            print("15-minute restorative walk")
            print("Keep your movement light and comfortable.")

        elif sleepScore >= 8 and foodScore >= 8:
            print("\nRecommended Workout:")

            if equipment:
                print("30-minute strength workout")
                print(f"Suggested equipment: {equipment}")
            else:
                print("30-minute cardio workout")

        else:
            print("\nRecommended Workout:")
            print("20-minute moderate-intensity walk")
            print("Maintain a comfortable pace.")

    # Log Movement
    def logMovement(self, steps: int, activeMinutes: int):

        if steps < 0 or activeMinutes < 0:
            print("Steps and active minutes cannot be negative.")
            return

        self.__dailySteps += steps
        self.__activeMinutes += activeMinutes

        self.saveModuleData()

        print("\nMovement logged successfully!")
        print(f"Total daily steps: {self.__dailySteps}")
        print(f"Total active minutes: {self.__activeMinutes}")

    # Update Break Compliance
    def updateBreakCompliance(self):

        totalBreaks = 5

        self.__breakCompliance = (
            min(self.__breaksCompleted, totalBreaks) / totalBreaks
        ) * 100

        self.saveModuleData()

        print("\nBreak Compliance Updated!")
        print(f"Breaks completed: {self.__breaksCompleted}/{totalBreaks}")
        print(f"Break compliance: {self.__breakCompliance:.2f}%")

    # Award Vitality Points
    def awardVitalityPoints(self):

        pointsEarned = 0

        # Award points for active minutes
        pointsEarned += self.__activeMinutes

        # Award 10 points for every completed movement break
        pointsEarned += self.__breaksCompleted * 10

        self.__vitalityPoints += pointsEarned

        self.saveModuleData()

        print("\nVitality Points Awarded!")
        print(f"Points earned: {pointsEarned}")
        print(f"Total Vitality Points: {self.__vitalityPoints}")

    # Calculate Movement Score
    def calculateScore(self):

        stepScore = min(self.__dailySteps / 10000, 1) * 40
        activeScore = min(self.__activeMinutes / 60, 1) * 30
        breakScore = self.__breakCompliance / 100 * 30

        totalScore = stepScore + activeScore + breakScore

        self.setScore(totalScore)

        return totalScore

    # Generate Movement Recommendation
    def generateRecommendation(self):

        score = self.calculateScore()

        if score >= 80:
            recommendation = (
                "Excellent movement progress! "
                "Continue your active lifestyle."
            )

        elif score >= 50:
            recommendation = (
                "Good progress! Try increasing your "
                "daily steps and active minutes."
            )

        else:
            recommendation = (
                "Your movement activity is low. "
                "Try taking short walking breaks "
                "and doing light exercises."
            )

        print("\nMovement Recommendation:")
        print(recommendation)

        self.saveModuleData()

        return recommendation
