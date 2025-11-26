"""
logging_setup.py
Author: Lorenzo Tantalo
Created: 2025-11-25
Last Updated: 2025-11-25

This module contains functions for setting up and handling the Logger.
"""

import logging
from logging import FileHandler

def setup_logging(logfile_path: str) -> None:
    """
    Setups the Logger object and extra handlers.
    
    Parameters
    ----------
    logfile_path: str
        a formatted string for the name of the logfile path
    ----------

    Returns
    -------
    None
    
    """
            
    logger = logging.getLogger()

    # Prevent duplicate handlers
    if logger.handlers:
        return

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # file handler
    fh = logging.FileHandler(logfile_path)
    fh.setFormatter(formatter)
    logger.addHandler(fh)

    # console handler
    ch = logging.StreamHandler()
    ch.setFormatter(formatter)
    logger.addHandler(ch)

def log_blank_line() -> None:
    """
    Creates a blank line with no log timestamp.
    
    Parameters
    ----------
    ----------

    Returns
    -------
    None
    
    """

    # Get root logger to access its handlers (where file handler is configured)
    root_logger = logging.getLogger()
    for handler in root_logger.handlers:
        if isinstance(handler, FileHandler):
            handler.stream.write("\n")
            handler.stream.flush()
            break  # only write once to the first file handler