from abc import ABCMeta, abstractmethod, ABC


class BaseService(ABC):
    """
    Base class for all service classes.

    All service classes should inherit from this class to ensure
    a consistent structure and shared functionality.
    """
    __metaclass__ = ABCMeta

    def __init__(self):
        pass

