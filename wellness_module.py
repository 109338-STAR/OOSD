'''
***************
Class WellnessModule Implemented by Chin Yi Zhong (109338) 
***************
'''
from abc import ABC, abstractmethod
from datetime import datetime
from data_manager import DataManager

class WellnessModule(ABC):
    '''Abstract base class for wellness modules'''

    def __init__(self, moduleName: str, dataManager: DataManager):
       self._moduleName: str = moduleName
       self._score: float = 0.0
       self._lastUpdated: datetime = datetime.now()
       self._dataManager: DataManager = dataManager

    def getScore(self) -> float:
        return self._score

    def setScore(self, score: float) -> None:
        self._score = round(max(0.0, min(100.0, score)), 2)
        self._lastUpdated = datetime.now()

    def displayMenu(self) -> None:
        print(f"\n--- {self._moduleName} Menu ---")

    @abstractmethod
    def calculateScore(self) -> float:
        '''Calculate and return the score for the module'''
        pass

    def loadModuleData(self) -> dict:
        '''Load module data from the data manager'''
        return self._dataManager.getModuleData(self._moduleName)

    def saveModuleData(self, data: dict) -> bool:
        '''Save module data using the data manager'''
        return self._dataManager.saveData(self._moduleName, {"score": self._score})

    def validateEntry(self, data: dict) -> bool:
        '''Validate the data entry for the module'''
        return bool(data) and all(v is not None and str(v).strip() != "" for v in data.values())

    @abstractmethod
    def generateRecommendation(self) -> str:
        '''Generate a recommendation based on the module's score'''
        pass