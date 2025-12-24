import json
import os
import logging

# IT Best Practice: Set up logging to track system health
logging.basicConfig(filename='system.log', level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')


class AutomationEngine:
    def __init__(self, file_path):
        self.file_path = file_path

    def run_pre_check(self):
        """Checks if the source file exists before processing (Troubleshooting)"""
        if not os.path.exists(self.file_path):
            logging.error(f"File {self.file_path} not found!")
            return False
        return True

    def validate_and_transform(self):
        """Ensures data integrity and transforms JSON (Data Integrity)"""
        try:
            with open(self.file_path, 'r') as f:
                data = json.load(f)

            # Simulate cleaning/filtering only SUCCESSFUL transactions
            cleaned_data = [item for item in data if item['status'] == 'SUCCESS']
            logging.info(f"Successfully validated {len(cleaned_data)} records.")
            return cleaned_data
        except Exception as e:
            logging.critical(f"System Failure: {e}")
            return None


if __name__ == "__main__":
    engine = AutomationEngine('raw_data.json')
    if engine.run_pre_check():
        processed_data = engine.validate_and_transform()
        print("System Task Complete. Check system.log for details.")