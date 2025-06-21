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


class Menu(Scene):
	def __init__(self):
		super().__init__()
  
	def load(self) -> None:
		color : list[Color] = [Application().asset_manager.get("black"), Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("orange"), Application().asset_manager.get("light_green")]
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

		cols = 3
		rows = 3
		btn_w_t = (Application().window_width * 0.80) / cols
		btn_h_t = (Application().window_height * 0.60) / rows
		btn_w = int(btn_w_t * 0.8)
		btn_h = int(btn_h_t * 0.85)
		spacing_x = (btn_w_t - btn_w) / 2
		spacing_y = (btn_h_t - btn_h) / 2
		offset_x  = (Application().window_width  - (Application().window_width * 0.8)) / 2
		offset_y  = (Application().window_height - (Application().window_height * 0.6)) / 2

		for i in range(9):
			w = sdl2.c_int()
			h = sdl2.c_int()
			ttf = font.get_ttf_font()
			sdlttf.TTF_SizeUTF8(ttf, buttonTitles[i].encode("utf-8"), w, h)
			label_w, label_h = w.value, h.value
			col = i % cols
			row = i // cols
			x = int(offset_x + col * btn_w_t + spacing_x)
			y = int(offset_y + row * btn_h_t + spacing_y)
			self.visual_components.append(Button(x, y, x + (btn_w - label_w) // 2, y + 15, btn_w, btn_h, font, buttonTitles[i], color[2], color[2], color[1], color[1], buttonEvents[i], Application()._renderer))
		sdlttf.TTF_SizeUTF8(font2.get_ttf_font(), "HOME".encode("utf-8"), w, h)
		self.visual_components.append(Label((Application().window_width - w.value) // 2, 80, font2, color[1], "HOME", Application()._renderer))
		sdlttf.TTF_SizeUTF8(font.get_ttf_font(), "2020-20-20   00:00:00".encode("utf-8"), w, h)
		self.date_Label = Label((Application().window_width - w.value) // 2, 30, font, color[1], datetime.now().strftime("%Y-%m-%d   %H:%M:%S"), Application()._renderer)
		self.visual_components.append(self.date_Label)
		self.visual_components.append(Image(50, 50, 267, 213, fill_car))
   
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.visual_components.clear()
  
	def handle_event(self) -> None:
		...
  
	def handle_update(self) -> None:
		if datetime.now().strftime("%Y-%m-%d   %H:%M:%S") != self.date_Label._text:
			self.date_Label.change_text(datetime.now().strftime("%Y-%m-%d   %H:%M:%S"))
  
	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw()