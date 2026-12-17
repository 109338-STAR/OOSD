'''
***************
Class Dashboard Implemented by Chin Yi Zhong (109338) 
***************
'''
import json
import os
from data_manager import DataManager
from food_module import FoodModule
from sleep_module import SleepModule
from movement_module import MovementModule
from connection_module import ConnectionModule

class YouthVitalDashboard:
    '''Main dashboard class for the Youth Vital application'''

    def __init__(self, userName: str = "Student"):
        self.__userName: str = userName
        self.__dataManager: DataManager = DataManager()
        self.__vitalityScore: float = 0.0
        self.__modules: list = [
            FoodModule(self.__dataManager),
            SleepModule(self.__dataManager),
            MovementModule(self.__dataManager),
            ConnectionModule(self.__dataManager),
        ]

    def calculateVitalityScore(self) -> float:
        '''Calculate the overall vitality score based on individual module scores'''
        food_score = self.__dataManager.getModuleScore("module1_food")
        sleep_score = self.__dataManager.getModuleScore("module2_sleep")
        move_score = self.__dataManager.getModuleScore("module3_movement")
        conn_score = self.__dataManager.getModuleScore("module4_social")

        self.__vitalityScore = round(
            (food_score * 0.25) + (sleep_score * 0.25) + (move_score * 0.25) + (conn_score * 0.25),
            2,
        )
        return self.__vitalityScore

    def navigateToModule(self, choice: int) -> None:
        '''Navigate to the selected module based on user choice'''
        index = choice - 1
        if 0 <= index < len(self.__modules):
            self.__modules[index].displayMenu()
        else:
            print("[Info] This module is not yet linked.")

    def displayDashboard(self) -> None:
        total = self.calculateVitalityScore()
        print("\n" + "=" * 54)
        print(f"   YOUTH VITAL DASHBOARD - Welcome, {self.__userName}!")
        print("=" * 54)
        print(f" Overall Vitality Score : {total} / 100")
        print("-" * 54)
        print(f" 1. Fuel & Nourish (Food)      : {self.__dataManager.getModuleScore('module1_food')}")
        print(f" 2. Rest & Reset (Sleep)       : {self.__dataManager.getModuleScore('module2_sleep')}")
        print(f" 3. Rise & Active (Movement)   : {self.__dataManager.getModuleScore('module3_movement')}")
        print(f" 4. Bond & Connect (Social)    : {self.__dataManager.getModuleScore('module4_social')}")
        print(" 5. Backup Shared Data")
        print(" 0. Exit")
        print("=" * 54)

    def run_main_dashboard(self) -> None:
        '''Run the main dashboard loop, allowing user interaction'''
        while True:
            self.displayDashboard()
            choice_str = input("Select option (0-5): ").strip()
            if choice_str == "0":
                print("Goodbye! Stay healthy with Youth Vital.")
                break
            elif choice_str == "5":
                self.__dataManager.backupData()
            elif choice_str in ["1", "2", "3", "4"]:
                self.navigateToModule(int(choice_str))
            else:
                print("[Error] Invalid option. Please enter 0-5.")

if __name__ == "__main__":
    app = YouthVitalDashboard()
    app.run_main_dashboard()