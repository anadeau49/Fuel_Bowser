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
		self.color : list[Color] = [Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("light_green"), Application().asset_manager.get("orange"), Application().asset_manager.get("purple")]
		self.font = Application().asset_manager.get("text")
		self.font3 = font3 = Application().asset_manager.get("littleText")
		font2 = Application().asset_manager.get("title")
		buttonTitles: list[str] = ["FILL CAR", "FILL BOWSER", "UTILITIES", "DRAIN CAR", "DRAIN BOWSER", "FUEL SELECTION","MANUAL", "VITALS", "EMPTY HOSES"]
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
			sdlttf.TTF_SizeUTF8(self.font.get_ttf_font(), buttonTitles[i].encode("utf-8"), w, h)
			label_w = w.value
			col = i % 3
			row = i // 3
			x = int(((Application().window_width  - (Application().window_width * 0.8)) / 2) + col * btn_w_t + ((btn_w_t - btn_w) / 2))
			y = int(((Application().window_height - (Application().window_height * 0.6)) / 2) + row * btn_h_t + ((btn_h_t - btn_h) / 2))
			self.visual_components.append(Button(x, y, x + (btn_w - label_w) // 2, y + 15, btn_w, btn_h, self.font, buttonTitles[i], self.color[1], self.color[2], self.color[0], self.color[0], buttonEvents[i], Application()._renderer))
			self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.visual_components[-1])
			self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONUP, self.visual_components[-1])
		sdlttf.TTF_SizeUTF8(font2.get_ttf_font(), "HOME".encode("utf-8"), w, h)
		self.visual_components.append(Label((Application().window_width - w.value) // 2, 80, font2, self.color[0], "HOME", Application()._renderer, 0, 0, None))
		self.visual_components.append(Image(194, 204, 214, 85, fill_car.get_texture()))
		self.visual_components.append(Image(540, 200, 196, 90, fill_bowser.get_texture()))
		self.visual_components.append(Image(889, 206, 188, 83, utilities.get_texture()))
		self.visual_components.append(Image(194, 370, 215, 82, drain_car.get_texture()))
		self.visual_components.append(Image(533, 354, 208, 100, drain_bowser.get_texture()))
		self.visual_components.append(Image(886, 364, 192, 88, fuel_selection.get_texture()))
		self.visual_components.append(Image(210, 528, 176, 83, manual.get_texture()))
		self.visual_components.append(Image(550, 520, 190, 91, vitals.get_texture()))
		self.visual_components.append(Image(930, 550, 110, 54, empty_hoses.get_texture()))
		sdlttf.TTF_SizeUTF8(self.font.get_ttf_font(), settings["box_texts"][3].encode("utf-8"), w, h)
		self.button = Button(50,665,50 + (300 - w.value) // 2,685,300,100,self.font, settings["box_texts"][3], self.color[4], self.color[4], self.color[4], self.color[0], EventsCode.SWITCH_FUEL, Application()._renderer)
		self.visual_components.append(self.button)
		string1 = settings["box_texts"][15] + " lb/l"
		sdlttf.TTF_SizeUTF8(self.font3.get_ttf_font(), string1.encode("utf-8"), w, h)
		self.label_button = Label(50 + (300 - w.value) // 2, 720, self.font3, self.color[0], string1, Application()._renderer, None, None, None)
		self.visual_components.append(self.label_button)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.button)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONUP, self.button)
		self.button_cell = Button(925, 665, 960, 695, 300,100,self.font, "LOAD CELL", self.color[3], self.color[3], self.color[3], self.color[0], None, Application()._renderer)
		self.visual_components.append(self.button_cell)
		self.label_cell = Label(950, 735, self.font3, self.color[0], "not ready for transport", Application()._renderer, None, None, None)
		self.visual_components.append(self.label_cell)
  
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.visual_components.clear()
  
	def handle_event(self) -> None:
		if Event.get_type() == sdl2.SDL_USEREVENT:
			if Event.get_event_code() == EventsCode.OPEN_FUEL_SELECTION_SCENE:
				Application().scene_manager.transition_to_scene(TransitType.PUSH, "FuelSelection")
			if Event.get_event_code() == EventsCode.OPEN_FILL_CAR_SCENE:
				Application().scene_manager.transition_to_scene(TransitType.PUSH, "FillCar")
			if Event.get_event_code() == EventsCode.OPEN_EMPTY_HOSES_SCENE:
				Application().scene_manager.transition_to_scene(TransitType.PUSH, "EmptyHoses")
			if Event.get_event_code() == EventsCode.SWITCH_FUEL:
				if self.button.bg_color == self.color[4]:
					self.button.bg_color = self.color[3]
					self.button.ho_color = self.color[3]
					self.button.br_color = self.color[3]
					self.button.change_text(settings["box_texts"][4])
					self.button.label.center_X(self.font, settings["box_texts"][4], 50, 300)
					string = settings["box_texts"][16] + " lb/l"
					self.label_button.change_text(string)
					self.label_button.center_X(self.font3, string, 50, 300)
				elif self.button.bg_color == self.color[3]:
					self.button.bg_color = self.color[2]
					self.button.ho_color = self.color[2]
					self.button.br_color = self.color[2]
					self.button.change_text(settings["box_texts"][5])
					self.button.label.center_X(self.font, settings["box_texts"][5], 50, 300)
					string = settings["box_texts"][17] + " lb/l"
					self.label_button.change_text(string)
					self.label_button.center_X(self.font3, string, 50, 300)
				elif self.button.bg_color == self.color[2]:
					self.button.bg_color = self.color[4]
					self.button.ho_color = self.color[4]
					self.button.br_color = self.color[4]
					self.button.change_text(settings["box_texts"][3])
					self.button.label.center_X(self.font, settings["box_texts"][3], 50, 300)
					string = settings["box_texts"][15] + " lb/l"
					self.label_button.change_text(string)
					self.label_button.center_X(self.font3, string, 50, 300)
		else:
			self.event_dispatcher.notify()
  
	def handle_update(self) -> None:
		self.hud.update()
  
	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw()