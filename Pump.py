import sdl2
import sdl2.sdlgfx as gfx
from VisualComponent import VisualComponent
from Observer import Observer
from Label import Label
from Color import Color

class Pump(VisualComponent, Observer):
	def __init__(self, x: int, y: int, x_Label : int, y_Label : int , width: int, height: int, font, text: str, background_color: Color, border_color: Color, text_color: Color, hovered_color: Color,renderer: sdl2.SDL_Renderer) -> None:
		super().__init__(x, y, width, height)
		self.bg_color = background_color
		self.br_color = border_color
		self.renderer = renderer
		self.ho_color = hovered_color
		self.label = Label(x, y, font, text_color, text, renderer, 0, 0, None)
		self.label.set_position(x_Label, y_Label)
		self.hover = False

	def set_position(self, x: int, y: int) -> None:
		super().set_position(x, y)
		self.label.set_position(self.rectangle.x + (self.rectangle.w - self.label.get_width()) // 2, self.rectangle.y + (self.rectangle.h - self.label.get_height()) // 2)

	def notification(self) -> None:
		...
    
	def change_text(self, text: str) -> None:
		self.label.change_text(text)

	def change_text_color(self, color: Color) -> None:
		self.label.change_color(color)

	def draw(self) -> None:
		col = self.ho_color if self.hover else self.bg_color
		r, g, b, a = col.to_tuple()
		br, bg, bb, ba = self.br_color.to_tuple()
		cx = self.rectangle.x + self.rectangle.w // 2 
		cy = self.rectangle.y + self.rectangle.h // 2
		radius = min(self.rectangle.w, self.rectangle.h) // 2
		gfx.filledCircleRGBA(self.renderer, cx, cy, radius, r, g, b, a)
		gfx.aacircleRGBA   (self.renderer, cx, cy, radius, br, bg, bb, ba)
		self.label.draw()
  
	def dispose(self) -> None:
		self.label.dispose() 