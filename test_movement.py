
from data_manager import DataManager
from movement_module import MovementModule

# Create DataManager
dataManager = DataManager()

# Create MovementModule
movement = MovementModule(dataManager)

# Test adding an activity
movement.addActivity("Walking", 15)
