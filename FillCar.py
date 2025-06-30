from Scene import Scene
from Application import Application
from Color import Color
from Image import Image
import sdl2.sdlttf as sdlttf
from Label import Label
import sdl2
from Hud import Hud
from Button import Button
from EventsCode import EventsCode
from SceneManager import TransitType
import sdl2
from Event import Event
from TextBox import TextBox
from Pump import Pump

class FillCar(Scene):
	def __init__(self):
		super().__init__()
  
	def load(self) -> None:
		self.hud = Hud(self)
		texte = "- Connect Fill/Drain Hose to fill pump drybreak\n- Connect Fill/Drain Hose to Fill/Drain connector on car\n- Connect Vent Hose to vent drybreak\n- Connect Vent Hose to vent connector on car\n- Select if Fill/Drain hose has been emptied or not\n- Enter Car Number and Driver Name\n- Input desired fill amount in selected unit\n- Press run when ready to dispense\n- Transaction will not continue if USB drive is not connected or if the load cell is locked"
		font = Application().asset_manager.get("text")
		font2 = Application().asset_manager.get("title")
		color : list[Color] = [Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("light_green")]
		return_arrow = Application().asset_manager.get("return_arrow")
		w = sdl2.c_int()
		h = sdl2.c_int()
		sdlttf.TTF_SizeUTF8(font2.get_ttf_font(), "FILL CAR".encode("utf-8"), w, h)
		self.visual_components.append(Label((Application().window_width - w.value) // 2, 80, font2, color[0], "FILL CAR", Application()._renderer, 0, 0, None))
		task = TextBox(140, 150, 190,200,1000,500,font, " ",color[1],color[0], color[0], Application()._renderer)
		task.label.change_text(texte, 950)
		self.visual_components.append(task)
		self.visual_components.append(Button(150,600,150,600,59,39,font, " ", color[1], color[1], color[1], color[1], EventsCode.PREVIOUS_SCENE, Application()._renderer))
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.visual_components[-1])
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONUP, self.visual_components[-1])
		self.visual_components.append(Image(150,600,59,39,return_arrow.get_texture()))
		self.visual_components.append(Pump(170,20,178,46,110,110,font, " ", color[1], color[0], color[0],color[2], Application()._renderer))
		self.visual_components[-1].label.change_text("   FILL\n PUMP",950)
		self.visual_components.append(Pump(320,20,328,46,110,110,font, " ", color[1], color[0], color[0],color[2], Application()._renderer))
		self.visual_components[-1].label.change_text("DRAIN\n PUMP",950)
		
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.hud.dispose()
		for comp in self.visual_components:
			comp.dispose()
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