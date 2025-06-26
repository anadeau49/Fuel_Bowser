from Scene import Scene
from Texture import Texture
from Image import Image
from Label import Label
from Application import Application
from EventsCode import EventsCode
from Button import Button
from Color import Color
import sdl2
import sdl2.sdlttf as sdlttf
from datetime import datetime
from Hud import Hud
from Event import Event
from SceneManager import TransitType
from Settings import settings


class Menu(Scene):
	def __init__(self):
		super().__init__()
  
	def load(self) -> None:
		self.hud = Hud(self)
		w = sdl2.c_int()
		h = sdl2.c_int()
		color : list[Color] = [Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("light_green"), Application().asset_manager.get("orange"), Application().asset_manager.get("purple")]
		font = Application().asset_manager.get("text")
		font2 = Application().asset_manager.get("title")
		buttonTitles: list[str] = ["Fill Car", "Fill Bowser", "Utilities", "Drain Car", "Drain Bowser", "Fuel Selection","Manual", "Vitals", "Empty Hoses"]
		buttonEvents : list[EventsCode] = [EventsCode.OPEN_FILL_CAR_SCENE, EventsCode.OPEN_FILL_BOWSER_SCENE, EventsCode.OPEN_UTILITIES_SCENE, EventsCode.OPEN_DRAIN_CAR_SCENE, EventsCode.OPEN_DRAIN_BOWSER_SCENE, EventsCode.OPEN_FUEL_SELECTION_SCENE, EventsCode.OPEN_MANUAL_SCENE, EventsCode.OPEN_VITALS_SCENE, EventsCode.OPEN_EMPTY_HOSES_SCENE]
		fill_car = Application().asset_manager.get("fill_car")
		fill_bowser = Application().asset_manager.get("fill_bowser")
		utilities = Application().asset_manager.get("utilities")
		drain_car = Application().asset_manager.get("drain_car")
		drain_bowser = Application().asset_manager.get("drain_bowser")
		fuel_selection = Application().asset_manager.get("fuel_selection")
		manual = Application().asset_manager.get("manual")
		vitals = Application().asset_manager.get("vitals")
		empty_hoses = Application().asset_manager.get("empty_hoses")
  
		btn_w_t = (Application().window_width * 0.80) / 3
		btn_h_t = (Application().window_height * 0.60) / 3
		btn_w = int(btn_w_t * 0.8)
		btn_h = int(btn_h_t * 0.85)
		
		for i in range(9):
			sdlttf.TTF_SizeUTF8(font.get_ttf_font(), buttonTitles[i].encode("utf-8"), w, h)
			label_w = w.value
			col = i % 3
			row = i // 3
			x = int(((Application().window_width  - (Application().window_width * 0.8)) / 2) + col * btn_w_t + ((btn_w_t - btn_w) / 2))
			y = int(((Application().window_height - (Application().window_height * 0.6)) / 2) + row * btn_h_t + ((btn_h_t - btn_h) / 2))
			self.visual_components.append(Button(x, y, x + (btn_w - label_w) // 2, y + 15, btn_w, btn_h, font, buttonTitles[i], color[1], color[2], color[0], color[0], buttonEvents[i], Application()._renderer))
			self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.visual_components[-1])
			self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONUP, self.visual_components[-1])
		sdlttf.TTF_SizeUTF8(font2.get_ttf_font(), "HOME".encode("utf-8"), w, h)
		self.visual_components.append(Label((Application().window_width - w.value) // 2, 80, font2, color[0], "HOME", Application()._renderer, 0, 0, None))
		self.visual_components.append(Image(194, 204, 214, 85, fill_car.get_texture()))
		self.visual_components.append(Image(540, 200, 196, 90, fill_bowser.get_texture()))
		self.visual_components.append(Image(889, 206, 188, 83, utilities.get_texture()))
		self.visual_components.append(Image(194, 370, 215, 82, drain_car.get_texture()))
		self.visual_components.append(Image(533, 354, 208, 100, drain_bowser.get_texture()))
		self.visual_components.append(Image(886, 364, 192, 88, fuel_selection.get_texture()))
		self.visual_components.append(Image(210, 528, 176, 83, manual.get_texture()))
		self.visual_components.append(Image(550, 520, 190, 91, vitals.get_texture()))
		self.visual_components.append(Image(930, 550, 110, 54, empty_hoses.get_texture()))
		self.visual_components.append(Button(50,665,100,680,300,100,font, settings["box_texts"][3], color[4], color[4], color[4], color[0], EventsCode.SWITCH_FUEL, Application()._renderer))
		
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.visual_components.clear()
  
	def handle_event(self) -> None:
		if Event.get_type() == sdl2.SDL_USEREVENT:
			if Event.get_event_code() == EventsCode.OPEN_FUEL_SELECTION_SCENE:
				Application().scene_manager.transition_to_scene(TransitType.PUSH, "FuelSelection")
		else:
			self.event_dispatcher.notify()
  
	def handle_update(self) -> None:
		self.hud.update()
  
	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw()