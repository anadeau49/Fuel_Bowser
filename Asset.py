from abc import ABC, abstractmethod

class Asset(ABC):
    @abstractmethod
    def getType(self) -> str:
        ...