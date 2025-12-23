from enum import Enum

class ServiceStatus(Enum):
    STOPPED = "stopped"
    RUNNING = "running"
    ERROR = "error"
