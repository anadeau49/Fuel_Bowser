from typing import Dict
from Observer import Observer
from Event import Event
from Observer import Observer
from Observable import Observable

class EventDispatcher:
	def __init__(self) -> None:
		self._events: Dict[int, Observable] = {}
		self._enabled: bool = True
 
	def enable(self) -> None:
		self._enabled = True

	def disable(self) -> None:
		self._enabled = False

	def bind(self, event_type: int, observer: Observer) -> None:
		if event_type not in self._events:
			self._events[event_type] = Observable()
		if observer not in self._events[event_type]._observers:
			self._events[event_type].subscribe(observer)

	def unbind(self, event_type: int, observer: Observer) -> None:
		if event_type in self._events:
			self._events[event_type].unsubscribe(observer)

	def clear(self) -> None:
		self._events.clear()

	def notify(self) -> None:
		if self._enabled:
			et = Event.get_type()
			if et in self._events:
				self._events[et].notify()
