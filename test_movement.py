
from data_manager import DataManager
from movement_module import MovementModule

# Create DataManager
dataManager = DataManager()

# Create MovementModule
movement = MovementModule(dataManager)

# Retrieve Movement data
movementData = dataManager.getModuleData(
    "module3_movement"
)

# Display collaborative output
print("\n===== YOUTHVITAL COLLABORATIVE OUTPUT =====")

print(
    "Active Minutes:",
    movementData.get("activeMinutes", 0)
)

print(
    "Vitality Points:",
    movementData.get("vitalityPoints", 0)
)

print(
    "Movement Score:",
    movementData.get("score", 0)
)

print("==========================================")
