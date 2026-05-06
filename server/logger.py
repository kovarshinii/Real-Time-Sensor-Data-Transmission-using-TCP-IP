import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    filename='system.log'
)

def log_message(message):
    logging.info(message)