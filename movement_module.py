'''
***************
Class MovementModule Implemented by Kasyful Azhim Bin Manja (110452)
***************
'''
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

        # Track previously awarded points
        self.__awardedActiveMinutes: int = 0
        self.__awardedBreaksCompleted: int = 0

        # Load previously saved movement data
        saved = self.loadModuleData()

        if saved:

            self.__activityRecords = saved.get(
                "activityRecords", []
            )

            self.__dailySteps = saved.get("dailySteps", 0)
            self.__activeMinutes = saved.get("activeMinutes", 0)
            self.__breaksCompleted = saved.get("breaksCompleted", 0)
            self.__vitalityPoints = saved.get("vitalityPoints", 0)
            self.__breakCompliance = saved.get("breakCompliance", 0.0)

            # Restore Vitality Points award history
            self.__awardedActiveMinutes = saved.get(
                "awardedActiveMinutes",
                min(self.__activeMinutes, self.__vitalityPoints)
            )

            remainingPoints = max(
                0,
                self.__vitalityPoints - self.__awardedActiveMinutes
            )

            self.__awardedBreaksCompleted = saved.get(
                "awardedBreaksCompleted",
                min(self.__breaksCompleted, remainingPoints // 10)
            )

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
            "awardedActiveMinutes": self.__awardedActiveMinutes,
            "awardedBreaksCompleted": self.__awardedBreaksCompleted,
            "score": self.getScore()
        }

        self._dataManager.saveData(
            self._moduleName, payload
        )

    # Display Interactive Movement Menu
    def displayMenu(self):

        while True:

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
            print("7. Award Vitality Points")
            print("8. View Movement Recommendation")
            print("9. Exit")
            print("================================")

            choice = input("Select option (1-9): ").strip()

            try:

                if choice == "1":

                    activity = input("Enter activity type: ")
                    duration = int(
                        input("Enter duration (minutes): ")
                    )

                    self.addActivity(activity, duration)

                elif choice == "2":

                    if not self.__activityRecords:
                        print("No activities available to modify.")
                        continue

                    for i, record in enumerate(self.__activityRecords):
                        print(
                            f"{i}. {record['activityType']} - "
                            f"{record['durationMins']} minutes"
                        )

                    index = int(input("Enter activity index: "))
                    newType = input("Enter new activity type: ")
                    newDuration = int(
                        input("Enter new duration (minutes): ")
                    )

                    self.modifyActivity(
                        index, newType, newDuration
                    )

                elif choice == "3":

                    if not self.__activityRecords:
                        print("No activities available to delete.")
                        continue

                    for i, record in enumerate(self.__activityRecords):
                        print(
                            f"{i}. {record['activityType']} - "
                            f"{record['durationMins']} minutes"
                        )

                    index = int(
                        input("Enter activity index to delete: ")
                    )

                    self.deleteActivity(index)

                elif choice == "4":

                    duration = int(
                        input("Enter break duration (3-5 minutes): ")
                    )

                    self.generateMovementBreak(duration)

                elif choice == "5":

                    self.recommendWorkout()

                elif choice == "6":

                    steps = int(input("Enter daily steps: "))
                    minutes = int(input("Enter active minutes: "))

                    self.logMovement(steps, minutes)

                elif choice == "7":

                    self.awardVitalityPoints()

                elif choice == "8":

                    self.generateRecommendation()

                elif choice == "9":

                    print("Returning to YouthVital Dashboard...")
                    break

                else:

                    print("Invalid choice. Please select 1-9.")

            except ValueError:

                print(
                    "Invalid input. Please enter a valid number."
                )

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
    def modifyActivity(
        self, index: int, newType: str, newDurationMins: int
    ):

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

        self.__activityRecords[index]["durationMins"] = (
            newDurationMins
        )

        self.saveModuleData()

        print("Activity updated successfully!")

    # Delete Activity
    def deleteActivity(self, index: int):

        if index < 0 or index >= len(self.__activityRecords):
            print("Invalid activity index.")
            return

        deletedActivity = self.__activityRecords.pop(index)

        self.saveModuleData()

        print(
            f"{deletedActivity['activityType']} deleted successfully!"
        )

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

        completed = input(
            "\nDid you complete this movement break? (y/n): "
        )

        if completed.lower().strip() == "y":

            self.__breaksCompleted += 1

            self.updateBreakCompliance()

            print("Movement break completed and recorded!")

        else:

            print("Movement break not recorded.")

    # Recommend Workout Using Shared Food and Sleep Data
    def recommendWorkout(
        self, sleepScore=None, foodScore=None, equipment=None
    ):

        # Retrieve Sleep score from Module 2
        if sleepScore is None:

            sleepScore = self._dataManager.getModuleScore(
                "module2_sleep"
            )

        # Retrieve Food score from Module 1
        if foodScore is None:

            foodScore = self._dataManager.getModuleScore(
                "module1_food"
            )

        print("\nShared Module Data:")
        print(f"Sleep Score: {sleepScore}")
        print(f"Food Score: {foodScore}")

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

        print(
            f"Breaks completed: "
            f"{self.__breaksCompleted}/{totalBreaks}"
        )

        print(
            f"Break compliance: "
            f"{self.__breakCompliance:.2f}%"
        )

    # Award Vitality Points Without Duplication
    def awardVitalityPoints(self):

        newActiveMinutes = (
            self.__activeMinutes - self.__awardedActiveMinutes
        )

        newBreaks = (
            self.__breaksCompleted -
            self.__awardedBreaksCompleted
        )

        pointsEarned = newActiveMinutes + (newBreaks * 10)

        if pointsEarned <= 0:

            print("\nNo new activity to award points.")
            return

        self.__vitalityPoints += pointsEarned

        # Update award history
        self.__awardedActiveMinutes = self.__activeMinutes

        self.__awardedBreaksCompleted = self.__breaksCompleted

        self.saveModuleData()

        print("\nVitality Points Awarded!")
        print(f"Points earned: {pointsEarned}")

        print(
            f"Total Vitality Points: "
            f"{self.__vitalityPoints}"
        )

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
