from Scene import Scene
from Application import Application
from Color import Color
from Image import Image
import sdl2.sdlttf as sdlttf
from Label import Label
import sdl2
from Hud import Hud
from KeyBoard import KeyBoard
from DigitalBox import DigitalBox
from typing import List
from Button import Button
from EventsCode import EventsCode
from Settings import settings
from SceneManager import TransitType
import sdl2
from Event import Event

class FuelSelection(Scene):
	def __init__(self):
		super().__init__()
  
	def load(self) -> None:
		...
		
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.visual_components.clear()

	def handle_event(self) -> None:
		if Event.get_type() == sdl2.SDL_USEREVENT:
			if Event.get_event_code() == EventsCode.PREVIOUS_SCENE:
				Application().scene_manager.transition_to_scene(TransitType.TRANSIT, "Menu")
		self.event_dispatcher.notify()
  
	def handle_update(self) -> None:
		self.hud.update()

	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw()