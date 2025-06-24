from Button import Button
import sdl2
from Event import Event
import ctypes, sdl2

class Key(Button):
	def __init__(self, x, y, lab_x, lab_y, w, h, font, label: str, bg, hover, border, text, key_code: int,renderer):
		super().__init__(x, y, lab_x, lab_y, w, h, font, label, bg, hover, border, text, None, renderer)
		self.key_code = key_code
		self.pressed = False    
		
	def notification(self) -> None:
		super().notification()
		if Event.get_type() == sdl2.SDL_MOUSEBUTTONDOWN and self.hover and not self.pressed:
			Event.setKey(self.key_code, self.label.get_text())
			self.pressed = True
		elif Event.get_type() == sdl2.SDL_MOUSEBUTTONUP and self.pressed:
			self.pressed = False
   
	def draw(self) -> None:
		super().draw()