'''
***************
Class SleepModule Implemented by Loweena Anak Atoi (110644) 
***************
'''
from datetime import datetime, timedelta
from typing import Optional
import random

from wellness_module import WellnessModule
from data_manager import DataManager


class SleepModule(WellnessModule):
    '''Module 2: Sleep Module - Manages bedtime settings, sleep records, sleep debt, screen-free compliance and wind-down recommendations'''

    def __init__(self, dataManager: DataManager):

        super().__init__("module2_sleep", dataManager)

        self.__sleepRecords: list = []
        self.__targetBedTime: str = "23:00"
        self.__targetSleepHours: float = 8.0
        self.__screenFreeBufferMinutes: int = 30
        self.__sevenDaySleepDebtHours: float = 0.0
        self.__sleepQuality: int = 0
        self.__actualSleepHours: float = 0.0
        self.__screenFreeCompliance: Optional[bool] = None

        # Load existing sleep data
        saved = self.loadModuleData()

        if saved:

            self.__sleepRecords = saved.get("sleepRecords", [])
            self.__targetBedTime = saved.get("targetBedTime", "23:00")
            self.__targetSleepHours = saved.get("targetSleepHours", 8.0)
            self.__screenFreeBufferMinutes = saved.get("screenFreeBufferMinutes", 30)
            self.__sevenDaySleepDebtHours = saved.get("sevenDaySleepDebtHours", 0.0)
            self.__sleepQuality = saved.get("sleepQuality", 0)
            self.__actualSleepHours = saved.get("hoursSlept", 0.0)
            self.__screenFreeCompliance = saved.get("screenFreeCompliance", None)

        #show latest info from previous records
        self.__updateSleepSummary()
        self.calculateSleepDebt()
        self.calculateScore()

    def setTargetBedTime(self, bedtime: str) -> None:
        '''Set the user's target bedtime'''

        try:

            datetime.strptime(bedtime, "%H:%M") #hour in 24h format and minutes

            self.__targetBedTime = bedtime

            self.saveModuleData()

            print("Target bedtime updated.")

        except ValueError:

            print("Please enter time in HH:MM format.")

    def setTargetSleepHours(self, hours: float) -> None:
        '''Set the user's target sleep duration'''

        if hours < 1 or hours > 16: #at least 1 condition true

            print("Target sleep hours must be between 1 and 16.")

            return

        self.__targetSleepHours = float(hours)

        self.calculateSleepDebt()
        self.calculateScore()
        self.saveModuleData()

        print("Target sleep hours updated.")

    def setScreenFreeBuffer(self, minutes: int) -> None:
        '''Set the screen-free buffer before bedtime.'''

        if minutes < 0 or minutes > 180: #cannot negative num

            print("Must be between 0 and 180 minutes.")

            return

        self.__screenFreeBufferMinutes = minutes

        self.saveModuleData()

        print("Screen-free buffer updated.")

    def calculateActualSleepHours(self, bedtime: str, wakeTime: str) -> float:
        '''Calculate actual sleep duration.'''

        bed = datetime.strptime(bedtime, "%Y-%m-%d %H:%M")
        wake = datetime.strptime(wakeTime, "%Y-%m-%d %H:%M") 

        #check if wake time is earlier or equal to bedtime, if early add 1 day
        if wake <= bed:

            wake += timedelta(days=1)

        hours = (wake - bed).total_seconds() / 3600 #1h=3600s

        if hours > 24:

            raise ValueError("Invalid sleep duration.")

        return round(hours, 2) #2d.p

    def addSleepLog(self, bedtime: str, wakeTime: str, quality: int) -> None:
        '''Add a new sleep record.'''

        #sleep quality 1-5
        if not 1 <= quality <= 5:

            print("Sleep quality must be between 1 and 5.")

            return

        try:

            bed = datetime.strptime(bedtime, "%Y-%m-%d %H:%M")
            wake = datetime.strptime(wakeTime, "%Y-%m-%d %H:%M")

            if wake <= bed:

                wake += timedelta(days=1)

            hours = self.calculateActualSleepHours(bedtime, wakeTime)

            entry = {
                "bedtime": bed.strftime("%Y-%m-%d %H:%M"),
                "wakeTime": wake.strftime("%Y-%m-%d %H:%M"),
                "sleepQuality": quality,
                "hoursSlept": hours
            }

            self.__sleepRecords.append(entry)

            self.__updateSleepSummary()
            self.calculateSleepDebt()
            self.calculateScore()
            self.saveModuleData()

            print("Sleep record added.")

        except ValueError:

            print("Invalid date or time. Use YYYY-MM-DD HH:MM.")

    def modifySleepLog(self, index: int, newBedtime: str, newWakeTime: str, newQuality: int) -> None:
        '''Modify sleep record.'''

        if index < 0 or index >= len(self.__sleepRecords):

            print("Invalid sleep record index.")

            return

        if not 1 <= newQuality <= 5:

            print("Sleep quality must be between 1 and 5.")

            return

        try:

            bed = datetime.strptime(newBedtime, "%Y-%m-%d %H:%M")
            wake = datetime.strptime(newWakeTime, "%Y-%m-%d %H:%M")

            if wake <= bed:

                wake += timedelta(days=1)

            hours = self.calculateActualSleepHours(
                newBedtime, newWakeTime
            )

            self.__sleepRecords[index] = {
                "bedtime": bed.strftime("%Y-%m-%d %H:%M"),
                "wakeTime": wake.strftime("%Y-%m-%d %H:%M"),
                "sleepQuality": newQuality,
                "hoursSlept": hours
            }

            self.__updateSleepSummary()
            self.calculateSleepDebt()
            self.calculateScore()
            self.saveModuleData()

            print("Sleep record updated.")

        except ValueError:

            print("Invalid date or time.")

    def deleteSleepLog(self, index: int) -> None:
        '''Delete an existing sleep record.'''

        if index < 0 or index >= len(self.__sleepRecords):

            print("Invalid sleep record index.")

            return

        removed = self.__sleepRecords.pop(index) #remove item from list

        self.__updateSleepSummary()
        self.calculateSleepDebt()
        self.calculateScore()
        self.saveModuleData()

        print("Deleted sleep record:", removed["bedtime"])

    def calculateSleepDebt(self) -> float:
        '''Calculate sleep debt over the past seven days.'''

        today = datetime.now().date()

        sevenDaysAgo = today - timedelta(days=6)

        dailySleep = {}

        for record in self.__sleepRecords:

            wake = datetime.strptime(record["wakeTime"], "%Y-%m-%d %H:%M")

            sleepDate = wake.date()

            if sevenDaysAgo <= sleepDate <= today:

                dailySleep[sleepDate] = dailySleep.get(sleepDate, 0) + record["hoursSlept"]

        totalDebt = 0.0

        for hours in dailySleep.values():

            dailyDebt = max(0, self.__targetSleepHours - hours)

            totalDebt += dailyDebt

        self.__sevenDaySleepDebtHours = round(totalDebt, 2)

        return self.__sevenDaySleepDebtHours

    def trackScreenFreeCompliance(self, lastScreenUseTime: str) -> bool:
        '''Check screen-free compliance before bedtime.'''

        try:

            screenTime = datetime.strptime(lastScreenUseTime, "%Y-%m-%d %H:%M")

            bedtimeTime = datetime.strptime(self.__targetBedTime, "%H:%M").time()

            targetBedtime = datetime.combine(screenTime.date(), bedtimeTime)

            if targetBedTime <= screenTime:

                targetBedTime += timedelta(days=1)

            screenFreeStart = targetBedTime - timedelta(minutes=self.__screenFreeBufferMinutes)

            self.__screenFreeCompliance = (screenTime <= screenFreeStart)

            self.saveModuleData()

            if self.__screenFreeCompliance:

                print("Screen-free target achieved.")

            else:

                print("Screen-free target not achieved.")

            return self.__screenFreeCompliance

        except ValueError:

            print("Invalid date or time.")

            return False

    def generateWindDownRoutine(self) -> str:
        '''Generate a five-minute offline activity'''

        activities = [

            "Spend 5 minutes writing in your journal.",

            "Try a 5-minute breathing exercise.",

            "Do 5 minutes of gentle stretching.",

            "Read a physical book for 5 minutes.",

            "Prepare your belongings for tomorrow."

        ]

        return random.choice(activities)

    def calculateScore(self) -> float:
        '''Calculate Sleep Score based on sleep duration and quality.'''

        if not self.__sleepRecords:

            self.setScore(0.0)

            return 0.0

        self.__updateSleepSummary()

        durationScore = min(self.__actualSleepHours / self.__targetSleepHours, 1.0) * 100

        qualityScore = (self.__sleepQuality / 5) * 100

        sleepScore = (durationScore * 0.7 + qualityScore * 0.3)

        sleepScore = round(sleepScore, 2)

        self.setScore(sleepScore)

        return sleepScore

    def generateRecommendation(self) -> str:
        '''Generate sleep recommendations.'''

        if not self.__sleepRecords:

            return "Please record your sleep first."

        debt = self.calculateSleepDebt()

        if debt >= 3:

            return "You have accumulated sleep debt. Try sleeping earlier."

        elif self.__sleepQuality <= 2:

            return "Your sleep quality is low. Try a relaxing routine."

        elif self.__screenFreeCompliance is False:

            return "Try reducing screen usage before bedtime."

        else:

            return "Good progress! Keep maintaining your sleep routine."

    def saveModuleData(self) -> None:
        '''Save sleep information to the shared JSON database'''

        payload = {

            "sleepRecords": self.__sleepRecords,

            "targetBedTime": self.__targetBedTime,

            "targetSleepHours": self.__targetSleepHours,

            "screenFreeBufferMinutes": self.__screenFreeBufferMinutes,

            "sevenDaySleepDebtHours": self.__sevenDaySleepDebtHours,

            "sleepQuality": self.__sleepQuality,

            "hoursSlept": self.__actualSleepHours,

            "screenFreeCompliance": self.__screenFreeCompliance,

            "score": self.getScore()
        }

        self._dataManager.saveData(self._moduleName, payload)

    def __updateSleepSummary(self) -> None:
        '''Update the latest sleep quality and duration.'''

        if not self.__sleepRecords:

            self.__sleepQuality = 0
            self.__actualSleepHours = 0.0

            return

        latest = max(self.__sleepRecords, key=lambda record: record["wakeTime"])

        self.__sleepQuality = latest["sleepQuality"]

        self.__actualSleepHours = latest["hoursSlept"]

    def displayMenu(self) -> None:
        '''Display the interactive menu for the Sleep Module.'''

        while True:

            print("\n" + "=" * 45)

            print("MODULE 2: SLEEP MODULE")

            print("=" * 45)

            print("Sleep Score:", self.getScore(), "/ 100")
            print("Target Bedtime:", self.__targetBedTime)
            print("Sleep Quality:", self.__sleepQuality, "/ 5")
            print("Sleep Debt:", self.__sevenDaySleepDebtHours, "hours")

            print("-" * 45)

            print("1. Set Target BedTime")
            print("2. Set Target Sleep Hours")
            print("3. Set Screen-Free Buffer")
            print("4. Add Sleep Record")
            print("5. Modify Sleep Record")
            print("6. Delete Sleep Record")
            print("7. Track Screen-Free Compliance")
            print("8. Generate Wind-Down Routine")
            print("9. View Sleep Records")
            print("10. Generate Recommendation")
            print("0. Back to Dashboard")

            print("=" * 45)

            choice = input("Enter your choice: ").strip()

            try:

                if choice == "1":

                    bedtime = input("Enter target bedtime (HH:MM): ")

                    self.setTargetBedTime(bedtime)

                elif choice == "2":

                    hours = float(input("Enter target sleep hours: "))

                    self.setTargetSleepHours(hours)

                elif choice == "3":

                    minutes = int(input("Enter screen-free buffer minutes: "))

                    self.setScreenFreeBuffer(minutes)

                elif choice == "4":

                    bed = input("Enter bedtime (YYYY-MM-DD HH:MM): ")

                    wake = input("Enter wake-up time (YYYY-MM-DD HH:MM): ")

                    quality = int(input("Enter sleep quality (1-5): "))

                    self.addSleepLog(bed, wake, quality)

                elif choice == "5":

                    self._print_records()

                    idx = int(input("Enter record index to modify: "))

                    bed = input("Enter new bedtime (YYYY-MM-DD HH:MM): ")

                    wake = input("Enter new wake-up time (YYYY-MM-DD HH:MM): ")

                    quality = int(input("Enter new sleep quality (1-5): "))

                    self.modifySleepLog(idx, bed, wake, quality)

                elif choice == "6":

                    self._print_records()

                    idx = int(input("Enter record index to delete: "))

                    self.deleteSleepLog(idx)

                elif choice == "7":

                    lastUse = input(
                        "Enter last screen use (YYYY-MM-DD HH:MM): "
                    )

                    self.trackScreenFreeCompliance(lastUse)

                elif choice == "8":

                    print(self.generateWindDownRoutine())

                elif choice == "9":

                    self._print_records()

                elif choice == "10":

                    print(self.generateRecommendation())

                elif choice == "0":

                    self.saveModuleData()

                    print("Returning to Dashboard.")

                    break

                else:

                    print("Invalid choice.")

            except ValueError:

                print("Please enter a valid input.")

    def _print_records(self) -> None:
        '''Display all recorded sleep information.'''

        if not self.__sleepRecords:

            print("No sleep records yet.")

            return

        print("\nSleep Records:")

        for idx, record in enumerate(self.__sleepRecords):

            print(
                f"[{idx}] {record['bedtime']} - "
                f"{record['wakeTime']} | "
                f"{record['hoursSlept']} hours | "
                f"Quality: {record['sleepQuality']}/5"
            )

if __name__ == "__main__":

    dm = DataManager()

    sleep_mod = SleepModule(dm)

    sleep_mod.displayMenu()
