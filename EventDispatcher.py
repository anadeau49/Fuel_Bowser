from typing import Dict
from Observer import Observer
from Event import Event
from Observer import Observer
from Observable import Observable

class EventDispatcher:
	_events: Dict[int, Observable] = {}

	@classmethod
	def bind(cls, event_type: int, observer: Observer) -> None:
		if event_type not in cls._events:
			cls._events[event_type] = Observable()
		if observer not in cls._events[event_type]._observers:
			cls._events[event_type].subscribe(observer)

	@classmethod
	def unbind(cls, event_type: int, observer: Observer) -> None:
		if event_type in cls._events:
			cls._events[event_type].unsubscribe(observer)

	@classmethod
	def clear(cls) -> None:
		cls._events.clear()

	@classmethod
	def notify(cls) -> None:
		et = Event.get_type()
		if et in cls._events:
			cls._events[et].notify()
