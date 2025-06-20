import sdl2
import sdl2.sdlgfx as gfx
from typing import Tuple
from VisualComponent import VisualComponent
from Observer import Observer
from Event import Event
from Label import Label
from Color import Color

class Button(VisualComponent, Observer):
	def __init__(self, x: int, y: int, x_Label : int, y_Label : int , width: int, height: int, font, text: str, background_color: Color, hovered_color: Color, border_color: Color, text_color: Color, event_type: int, renderer: sdl2.SDL_Renderer) -> None:
		super().__init__(x, y, width, height)
		self.event_type = event_type
		self.bg_color = background_color
		self.ho_color = hovered_color
		self.br_color = border_color
		self.is_hovered = False
		self.renderer = renderer
		self.label = Label(x, y, font, text_color, text, renderer)
		self.label.set_position(x_Label, y_Label)

	def set_position(self, x: int, y: int) -> None:
		self.set_position(x, y)
		self.label.set_position(self.rectangle.x + (self.rectangle.w - self.label.get_width()) // 2, self.rectangle.y + (self.rectangle.h - self.label.get_height()) // 2)

	def notification(self) -> None:
		et = Event.get_type()
		if et == sdl2.SDL_FINGERUP:
			tf = Event.get_finger_up()
			win_w, win_h = Event.get_window_size(self.window)
			tx = int(tf.x * win_w)
			ty = int(tf.y * win_h)
			rx, ry, rw, rh = (self.rectangle.x, self.rectangle.y, self.rectangle.w, self.rectangle.h)
			if rx <= tx < rx + rw and ry <= ty < ry + rh:
				Event.push(self.event_type)
    
	def change_text(self, text: str) -> None:
		self.label.change_text(text)
		self.label.set_position()

	def change_text_color(self, color: Color) -> None:
		self.label.change_color(color)

	def draw(self) -> None:
		col = self.ho_color if self.is_hovered else self.bg_color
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