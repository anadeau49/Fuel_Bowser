from typing import List
from Observer import Observer

class Observable:
    def __init__(self):
        self._observers: set[Observer] = set()

    def subscribe(self, observer: Observer) -> None:
        self._observers.add(observer)

    def unsubscribe(self, observer: Observer) -> None:
        self._observers.discard(observer)

    def notify(self) -> None:
        for observer in self._observers:
            observer.notification()