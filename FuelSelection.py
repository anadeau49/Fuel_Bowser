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
		self.carNumber = DigitalBox(10,10,20,10, font, "", color[1], color[2], color[0], color[0])
		self.visual_components.append(Button(x, y, x + (btn_w - label_w) // 2, y + 15, btn_w, btn_h, font, buttonTitles[i], color[1], color[2], color[0], color[0], buttonEvents[i], Application()._renderer))
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.visual_components[-1])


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

