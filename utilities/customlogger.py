from datetime import datetime
import logging
import os

class LogGen:
    @staticmethod
    def loggen():
        log_dir = os.path.join(os.getcwd(), "Logs")
        if not os.path.exists(log_dir):
            os.makedirs(log_dir)

        log_file = os.path.join(log_dir, f"testlog_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log")
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        # File Handler only
        fh = logging.FileHandler(log_file)
        fh.setFormatter(logging.Formatter('%(asctime)s - %(levelname)s - %(message)s'))
        logger.addHandler(fh)
        return logger




