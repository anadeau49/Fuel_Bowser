from abc import ABC, abstractmethod
from typing import List
from VisualComponent import VisualComponent
from EventDispatcher import EventDispatcher

class Scene(ABC):
	needs_text_input: bool = False
	def __init__(self):
		self.visual_components: List[VisualComponent] = []
		self.event_dispatcher = EventDispatcher()

	@abstractmethod
	def load(self) -> None:
		"""Load the scene’s resources and state."""
		...

	@abstractmethod
	def unload(self) -> None:
		"""Clean up the scene’s resources."""
		...

	@abstractmethod
	def handle_event(self) -> None:
		"""Process all pending events."""
		...

	@abstractmethod
	def handle_update(self) -> None:
		"""Update scene logic given the time since last frame."""
		...

	@abstractmethod
	def handle_refresh(self) -> None:
		"""Redraw or refresh the scene."""
		...
  
	def on_enter(self) -> None:
		self.event_dispatcher.enable()
  
	def on_exit(self) -> None:
		self.event_dispatcher.disable()
  
	def on_pause(self)  -> None:
		pass

	def on_resume(self) -> None: 
		pass