from abc import ABCMeta, abstractmethod, ABC
import logging

# Configure the logging system for the entire application
logging.basicConfig(
    level=logging.INFO  # Set the lowest level to capture all messages
    # format='%(asctime)s - %(name)-10s - %(levelname)-8s - %(message)s'
)

class BaseService(ABC):
    """
    Base class for all service classes.

    All service classes should inherit from this class to ensure
    a consistent structure and shared functionality.
    """
    __metaclass__ = ABCMeta

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)
        pass

