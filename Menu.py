from Scene import Scene
from Texture import Texture
from Image import Image
from Label import Label
from Application import Application
from EventsCode import EventsCode
from Button import Button
from Color import Color

class Menu(Scene):
	def __init__(self):
		super().__init__()
	def load(self) -> None:
		color : list[Color] = [Application().asset_manager.get("black"), Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("orange"), Application().asset_manager.get("light_green")]
		font = Application().asset_manager.get("text")
		buttonTitles: list[str] = ["Fill Car", "Fill Bowser", "Utilities", "Drain Car", "Drain Bowser", "Fuel Selection","Manual", "Vitals", "Empty Hoses"]
		buttonEvents : list[EventsCode] = [EventsCode.OPEN_FILL_CAR_SCENE, EventsCode.OPEN_FILL_BOWSER_SCENE, EventsCode.OPEN_UTILITIES_SCENE, EventsCode.OPEN_DRAIN_CAR_SCENE, EventsCode.OPEN_DRAIN_BOWSER_SCENE, EventsCode.OPEN_FUEL_SELECTION_SCENE, EventsCode.OPEN_MANUAL_SCENE, EventsCode.OPEN_VITALS_SCENE, EventsCode.OPEN_EMPTY_HOSES_SCENE]
		for i in range(1):
			self.visual_components.append(Button(10, 10, 5, 5, 10, 10, font, "allo", color[3], color[2], color[4], color[2], buttonEvents[i], Application()._renderer))
   
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.visual_components.clear()
  
	def handle_event(self) -> None:
		...
  
	def handle_update(self) -> None:
		...
  
	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw(self)