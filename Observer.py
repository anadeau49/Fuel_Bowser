from abc import ABC, abstractmethod
from typing import List

class Observer(ABC):
    @abstractmethod
    def notification(self) -> None:
        ...

class Observable:
    _observers: List[Observer] = []

    @classmethod
    def subscribe(cls, observer: Observer) -> None:
        cls._observers.append(observer)

    @classmethod
    def unsubscribe(cls, observer: Observer) -> None:
        cls._observers.remove(observer)

    @classmethod
    def notify(cls) -> None:
        for observer in list(cls._observers):
            observer.notification()
