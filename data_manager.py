'''
***************
Class DataManager Implemented by Chin Yi Zhong (109338) 
***************
'''
import json
import os
import shutil
from datetime import datetime

class DataManager:
    '''This class is responsible for managing json file'''

    def __init__(self, file_path: str = "youth_vital_data.json"):
        self.__filePath: str = file_path
        self.__cachedData: dict = {}
        self.__isLoaded: bool = False
        self.__lastSaveTime = datetime.now()
        self.loadData()

    def loadData(self) -> dict:
        default_data = {
                "module1_food": {
                "nourishmentScore": 0.0,
                "waterIntakeMl": 0,
                "energyCrashAlert": 
                "No crash predicted.",                    
                "mealRecords": [],
                },
                "module2_sleep": {"score": 0.0},
                "module3_movement": {"score": 0.0},
                "module4_social": {"score": 0.0}
            }
        
        if not os.path.exists(self.__filePath) or os.path.getsize(self.__filePath) == 0:
            self.__cachedData = default_data
            with open(self.__filePath, "w") as f:
                json.dump(self.__cachedData, f, indent=4)

        else:
            try:
                with open(self.__filePath, "r") as f:
                    self.__cachedData = json.load(f)
            except json.JSONDecodeError:
                self.__cachedData = default_data
                with open(self.__filePath, "w") as f:
                    json.dump(self.__cachedData, f, indent=4)
           

        self.__isLoaded = True
        return self.__cachedData

    def saveData(self, moduleKey: str, data: dict) -> bool:
        '''Save data for a specific module'''
        try:
            if not self.__isLoaded:
                self.loadData()
            self.__cachedData[moduleKey] = data
            with open(self.__filePath, "w") as f:
                json.dump(self.__cachedData, f, indent=4)
            self.__lastSaveTime = datetime.now()
            return True
        except Exception as e:
            print(f"Error occurred while saving data: {e}")
            return False

    def getModuleData(self, moduleKey: str) -> dict:
        '''Retrieve data for a specific module'''
        self.loadData()
        return self.__cachedData.get(moduleKey, {})

    def getModuleScore(self, moduleKey: str) -> float:
        '''Retrieve the score for a specific module'''
        data = self.getModuleData(moduleKey)
        return float(data.get("nourishmentScore", data.get("score", 0.0)))

    def backupData(self) -> None:
        if os.path.exists(self.__filePath):
            backup_path = f"{self.__filePath}.bak"
            shutil.copy2(self.__filePath, backup_path)
            print(f"[Backup] Data backed up to {backup_path}")