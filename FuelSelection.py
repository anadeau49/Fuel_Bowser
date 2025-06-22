from Scene import Scene
from Application import Application
from Color import Color
from Image import Image
from datetime import datetime
import sdl2.sdlttf as sdlttf
from Label import Label
import sdl2
from Hud import Hud
from KeyBoard import KeyBoard

class FuelSelection(Scene):
	def __init__(self):
		super().__init__()

	def load(self) -> None:
		self.hud = Hud(self)
		self.keyboard = KeyBoard()
		self.visual_components.append(self.keyboard)


	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.visual_components.clear()

	def handle_event(self) -> None:
		...

	def handle_update(self) -> None:
		self.hud.update()

	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw()

