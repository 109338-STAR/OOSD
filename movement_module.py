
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
