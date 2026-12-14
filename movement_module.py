
from datetime import datetime
from typing import Optional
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

        # Movement records
        self.__movementRecords: list = []

        # Daily movement information
        self.__dailySteps: int = 0
        self.__activeMinutes: int = 0
        self.__breakCompliance: int = 0

        # Gamification
        self.__vitalityPoints: int = 0

        # Load previously saved movement data
        saved = self.loadModuleData()

        if saved:
            self.__movementRecords = saved.get("movementRecords", [])
            self.__dailySteps = saved.get("dailySteps", 0)
            self.__activeMinutes = saved.get("activeMinutes", 0)
            self.__breakCompliance = saved.get("breakCompliance", 0)
            self.__vitalityPoints = saved.get("vitalityPoints", 0)
            self.setScore(saved.get("score", 0.0))
