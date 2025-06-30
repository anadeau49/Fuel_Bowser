import sdl2
import sdl2.sdlgfx as gfx
from VisualComponent import VisualComponent
from Observer import Observer
from Label import Label
from Color import Color
from Application import Application
from Image import Image

class LoadCell(VisualComponent, Observer):
	def __init__(self, x: int, y: int, x_Label : int, y_Label : int , width: int, height: int, font, font2 ,text: str, background_color: Color, hovered_color: Color, border_color: Color, text_color: Color, renderer: sdl2.SDL_Renderer) -> None:
		super().__init__(x, y, width, height)
		self.bg_color = background_color
		self.ho_color = hovered_color
		self.br_color = border_color
		self.hover = False
		self.renderer = renderer
		self.label = Label(x, y, font, text_color, text, renderer, 0, 0, None)
		self.label.set_position(x_Label, y_Label)
		self.label2 = Label(950, 735, font2, text_color, "not ready for transport", Application()._renderer, None, None, None)
		lock = Application().asset_manager.get("lock")
		unlock = Application().asset_manager.get("unlock")
		self.lock_image = Image(x+210,y+10,50,50,lock.get_texture())
		self.unlock_image = Image(x+210,y+10,50,50,unlock.get_texture())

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
		sdl2.SDL_SetRenderDrawBlendMode(self.renderer, sdl2.SDL_BLENDMODE_BLEND)
		x1 = self.rectangle.x
		y1 = self.rectangle.y
		x2 = x1 + self.rectangle.w
		y2 = y1 + self.rectangle.h
		radius = 10  
		gfx.roundedBoxRGBA(self.renderer, x1, y1, x2, y2, radius, r, g, b, a)  
		br, bg, bb, ba = self.br_color.to_tuple()
		gfx.roundedRectangleRGBA(self.renderer, x1, y1, x2, y2, radius, br, bg, bb, ba)
		self.label.draw()
		self.unlock_image.draw()
  
	def dispose(self) -> None:
		self.label.dispose()
		self.label2.dispose()
		self.lock_image.dispose()
		self.unlock_image.dispose()