import logging
import os

# Ensure reports folder exists
os.makedirs("reports", exist_ok=True)

# Create logger
logger = logging.getLogger("GUVI_Automation")
logger.setLevel(logging.INFO)

# Formatter
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(funcName)s - %(message)s")

# Console handler
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

# File handler (overwrite each run)
file_handler = logging.FileHandler("reports/test_execution.log", mode="w",)
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)






