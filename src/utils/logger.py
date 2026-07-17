import logging

def get_logger(name: str) -> logging.Logger:
    """Return a configured logger for the given module name.
    
    Args:
        name: Module name, typically passed as __name__.

    Return:
        A logger that writes timestamped messages to the console.
    """
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger