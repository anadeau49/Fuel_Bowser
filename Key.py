from Button import Button
import sdl2

class Key(Button):
	def __init__(self, x, y, lab_x, lab_y, w, h, font, label: str, bg, hover, border, text, key_code: int,renderer):
		super().__init__(x, y, lab_x, lab_y, w, h, font, label, bg, hover, border, text, sdl2.SDL_KEYDOWN, renderer)
		self.key_code = key_code
		
	def notification(self) -> None:
		...
  
	def draw(self) -> None:
		...