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
from DigitalBox import DigitalBox

class FuelSelection(Scene):
	def __init__(self):
		super().__init__()

	def load(self) -> None:
		self.keyboard = KeyBoard(self)
		self.hud = Hud(self)
		font = Application().asset_manager.get("text")
		color : list[Color] = [Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("light_green")]
		self.visual_components.append(DigitalBox(50,50,100,20, font, " ", color[1], color[2], color[0], color[0]))
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.visual_components[-1])
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.visual_components[-1])
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.visual_components[-1])
  
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.visual_components.clear()

	def handle_event(self) -> None:
		self.event_dispatcher.notify()

	def handle_update(self) -> None:
		self.hud.update()

	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw()

