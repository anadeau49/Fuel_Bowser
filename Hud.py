from Application import Application
from Color import Color
from Image import Image
from datetime import datetime
import sdl2.sdlttf as sdlttf
from Label import Label
import sdl2
from Scene import Scene

class Hud():
	def __init__(self, scene : Scene):
		self.scene = scene
		w = sdl2.c_int()
		h = sdl2.c_int()
		color : list[Color] = [Application().asset_manager.get("white")]
		font = Application().asset_manager.get("text")
		logo = Application().asset_manager.get("logo")
		scene.visual_components.append(Image(410, 625, 466, 176, logo.get_texture()))
		sdlttf.TTF_SizeUTF8(font.get_ttf_font(), "2020-20-20   00:00:00".encode("utf-8"), w, h)
		self.date_Label = Label((Application().window_width - w.value) // 2, 30, font, color[0], datetime.now().strftime("%Y-%m-%d   %H:%M:%S"), Application()._renderer, 0, 0, None)
		scene.visual_components.append(self.date_Label)
  
	def update(self) -> None:
		if datetime.now().strftime("%Y-%m-%d   %H:%M:%S") != self.date_Label.text:
			self.date_Label.change_text(datetime.now().strftime("%Y-%m-%d   %H:%M:%S"))
   
	def dispose(self):
		self.date_Label.dispose()
