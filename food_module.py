'''
***************
Class FoodModule Implemented by Chin Yi Zhong (109338) 
***************
'''
from datetime import datetime
from typing import Optional
from wellness_module import WellnessModule
from data_manager import DataManager


class FoodModule(WellnessModule):
    '''Module 1: Fuel & Nourish (Food) - Manages dietary intake, water consumption, and nourishment score'''
    VALID_CATEGORIES = ["Whole Foods", "Ultra-Processed", "Sugar"]

    def __init__(self, dataManager: DataManager):
        super().__init__("module1_food", dataManager)
        self.__mealRecords: list = []
        self.__waterIntakeMl: int = 0
        self.__nourishmentScore: float = 0.0
        self.__energyCrashAlert: str = "Energy levels stable. No crash predicted."

        '''Load existing data from the data manager if available'''
        saved = self.loadModuleData()
        if saved:
            self.__mealRecords = saved.get("mealRecords", [])
            self.__waterIntakeMl = saved.get("waterIntakeMl", 0)
            self.__nourishmentScore = saved.get("nourishmentScore", 0.0)
            self.__energyCrashAlert = saved.get("energyCrashAlert", self.__energyCrashAlert)
            self.setScore(self.__nourishmentScore)

    
    def addMeal(self, name: str, category: str) -> None:
        '''Add a meal record with name and category'''
        if category not in self.VALID_CATEGORIES:
            print(f"[Error] Invalid category. Valid options: {', '.join(self.VALID_CATEGORIES)}")
            return

        entry = {
            "name": name,
            "category": category,
            "time": datetime.now().strftime("%H:%M"),
        }
        if not self.validateEntry(entry):
            print("[Error] Meal name cannot be empty.")
            return

        self.__mealRecords.append(entry)
        self.calculateScore()
        self.predictEnergyCrash()
        self.saveModuleData()
        print(f"[Success] Meal added: {name} ({category})")

    def modifyMeal(self, index: int, newName: str, newCategory: str) -> None:
        '''Modify an existing meal record by index'''
        if index < 0 or index >= len(self.__mealRecords):
            print("[Error] Invalid meal index.")
            return
        if newCategory not in self.VALID_CATEGORIES:
            print(f"[Error] Invalid category. Valid options: {', '.join(self.VALID_CATEGORIES)}")
            return
        if not newName.strip():
            print("[Error] New meal name cannot be empty.")
            return

        self.__mealRecords[index]["name"] = newName.strip()
        self.__mealRecords[index]["category"] = newCategory
        self.calculateScore()
        self.predictEnergyCrash()
        self.saveModuleData()
        print(f"[Success] Meal at index {index} updated to '{newName}' ({newCategory}).")

    def deleteMeal(self, index: int) -> None:
        if index < 0 or index >= len(self.__mealRecords):
            print("[Error] Invalid meal index.")
            return

        removed = self.__mealRecords.pop(index)
        self.calculateScore()
        self.predictEnergyCrash()
        self.saveModuleData()
        print(f"[Success] Deleted meal: {removed['name']} ({removed['category']})")

    def logWaterIntake(self, waterMl: int) -> None:
        '''Log water intake in ml'''
        if waterMl <= 0:
            print("[Error] Water intake must be greater than 0 ml.")
            return

        self.__waterIntakeMl += waterMl
        self.saveModuleData()
        print(f"[Success] Logged {waterMl} ml. Total water intake: {self.__waterIntakeMl} ml.")

    def calculateScore(self) -> float:
        '''Calculate the nourishment score based on meal records'''
        if not self.__mealRecords:
            self.__nourishmentScore = 0.0
            self.setScore(0.0)
            return 0.0

        score_map = {
            "Whole Foods": 100.0,
            "Ultra-Processed": 40.0,
            "Sugar": 10.0,
        }
        total = sum(score_map.get(m["category"], 0.0) for m in self.__mealRecords)
        self.__nourishmentScore = round(total / len(self.__mealRecords), 2)
        self.setScore(self.__nourishmentScore)
        return self.__nourishmentScore

    def recommendMeal(self, prepTime: int, budget: Optional[float] = None) -> str:
        '''Recommend a meal based on preparation time and optional budget'''

        if prepTime <= 5:
            meal = "Oatmeal with Banana & Peanut Butter"
            cost = 4.50
        elif prepTime <= 10:
            meal = "Egg & Vegetable Noodles (healthy instant noodle upgrade)"
            cost = 6.00
        else:
            meal = "Steamed Chicken Breast, Broccoli & Brown Rice"
            cost = 10.00

        if budget is None:
            return f"Recommended ({prepTime} mins prep): {meal}"
        else:
            if budget >= cost:
                return f"Recommended ({prepTime} mins prep, within RM{budget:.2f}): {meal} (Est. RM{cost:.2f})"
            else:
                return f"Budget Tip (RM{budget:.2f} limit): Boiled Eggs & Whole-Wheat Bread (Est. RM3.50)"

    def predictEnergyCrash(self) -> str:
        '''Predict potential energy crash based on recent sugar intake'''
        sugar_meals = [m for m in self.__mealRecords if m["category"] == "Sugar"]
        if not sugar_meals:
            self.__energyCrashAlert = "Energy levels stable. No high-sugar crash predicted."
            return self.__energyCrashAlert

        latest = sugar_meals[-1]
        try:
            hour, minute = map(int, latest["time"].split(":"))
            crash_time = f"{(hour + 2) % 24:02d}:{minute:02d}"
        except ValueError:
            crash_time = "in ~2 hours"

        self.__energyCrashAlert = (
            f"High sugar detected ({latest['name']}). Anticipating an energy crash around {crash_time}."
        )
        return self.__energyCrashAlert

    def generateRecommendation(self) -> str:
        '''Generate overall dietary recommendation based on nourishment score and water intake'''
        if self.__nourishmentScore < 50:
            diet_tip = "Increase Whole Foods intake to boost your Nourishment Score."
        else:
            diet_tip = "Great dietary balance! Keep prioritizing whole foods."

        if self.__waterIntakeMl < 1500:
            water_tip = f"Drink more water ({1500 - self.__waterIntakeMl} ml left to reach 1500 ml goal)."
        else:
            water_tip = "Daily hydration target achieved!"

        return f"{diet_tip} | {water_tip}"

    def saveModuleData(self) -> None:
        '''Save the current state of the module to the data manager'''
        payload = {
            "nourishmentScore": self.__nourishmentScore,
            "waterIntakeMl": self.__waterIntakeMl,
            "energyCrashAlert": self.__energyCrashAlert,
            "mealRecords": self.__mealRecords,
        }
        self._dataManager.saveData(self._moduleName, payload)

    def displayMenu(self) -> None:
        '''Display the interactive menu for the Food Module'''
        while True:
            print("\n" + "=" * 54)
            print("       MODULE 1: FUEL & NOURISH (FOOD MODULE)")
            print("=" * 54)
            print(f" Nourishment Score  : {self.__nourishmentScore} / 100")
            print(f" Water Intake       : {self.__waterIntakeMl} ml")
            print(f" Energy Crash Alert : {self.__energyCrashAlert}")
            print("-" * 54)
            print(" 1. addMeal                - Log a meal")
            print(" 2. modifyMeal             - Modify a logged meal")
            print(" 3. deleteMeal             - Delete a logged meal")
            print(" 4. logWaterIntake         - Log water intake (ml)")
            print(" 5. recommendMeal          - Get meal recommendation")
            print(" 6. generateRecommendation - View overall nutrition advice")
            print(" 7. View Meal Records      - List all logged meals")
            print(" 0. Back to Dashboard")
            print("=" * 54)

            choice = input("Select command (0-7): ").strip()

            if choice == "1":
                name = input("Enter meal name: ").strip()
                print("Category: 1. Whole Foods | 2. Ultra-Processed | 3. Sugar")
                c = input("Choose category (1-3): ").strip()
                cat_map = {"1": "Whole Foods", "2": "Ultra-Processed", "3": "Sugar"}
                self.addMeal(name, cat_map.get(c, ""))

            elif choice == "2":
                self._print_records()
                try:
                    idx = int(input("Enter meal index to modify: ").strip())
                    new_name = input("Enter new meal name: ").strip()
                    print("New Category: 1. Whole Foods | 2. Ultra-Processed | 3. Sugar")
                    c = input("Choose new category (1-3): ").strip()
                    cat_map = {"1": "Whole Foods", "2": "Ultra-Processed", "3": "Sugar"}
                    self.modifyMeal(idx, new_name, cat_map.get(c, ""))
                except ValueError:
                    print("[Error] Index must be an integer.")

            elif choice == "3":
                self._print_records()
                try:
                    idx = int(input("Enter meal index to delete: ").strip())
                    self.deleteMeal(idx)
                except ValueError:
                    print("[Error] Index must be an integer.")

            elif choice == "4":
                try:
                    ml = int(input("Enter water intake in ml (e.g., 250): ").strip())
                    self.logWaterIntake(ml)
                except ValueError:
                    print("[Error] Water intake must be an integer.")

            elif choice == "5":
                try:
                    prep = int(input("Enter available prep time in minutes (e.g., 5, 10, 20): ").strip())
                    use_budget = input("Filter by budget (RM)? (y/n): ").strip().lower()
                    if use_budget == "y":
                        b = float(input("Enter max budget in RM (e.g., 8.0): ").strip())
                        print(self.recommendMeal(prep, b))  
                    else:
                        print(self.recommendMeal(prep))     
                except ValueError:
                    print("[Error] Please enter valid numeric values.")

            elif choice == "6":
                print(f"\n[Advice] {self.generateRecommendation()}")

            elif choice == "7":
                self._print_records()

            elif choice == "0":
                self.saveModuleData()
                break
            else:
                print("[Error] Invalid choice. Enter 0-7.")

    def _print_records(self) -> None:
        if not self.__mealRecords:
            print("\n[Info] No meal records yet.")
            return
        print("\n[Logged Meal Records]:")
        for idx, m in enumerate(self.__mealRecords):
            print(f"  [{idx}] {m['name']} - {m['category']} (Logged at {m['time']})")


# Example usage of the FoodModule
if __name__ == "__main__":
    dm = DataManager()
    food_mod = FoodModule(dm)
    food_mod.displayMenu()