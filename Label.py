import sdl2
import sdl2.sdlttf as sdlttf
from typing import Tuple
from VisualComponent import VisualComponent
from Color import Color
from Font import Font

class Label(VisualComponent):
	def __init__(self, x: int, y: int, font: Font, color: Color, text: str, renderer: sdl2.SDL_Renderer) -> None:
		r, g, b, a = color.to_tuple()
		sdl_color = sdl2.SDL_Color(r, g, b, a)
		surface = sdlttf.TTF_RenderUTF8_Blended(font.get_ttf_font(), text.encode("utf-8"), sdl_color)
		tex = sdl2.SDL_CreateTextureFromSurface(renderer, surface)
		w = sdl2.c_int(surface.contents.w)
		h = sdl2.c_int(surface.contents.h)
		sdl2.SDL_FreeSurface(surface)
		super().__init__(x, y, w.value, h.value)
		self._texture = tex
		self.renderer = renderer
		self._text = text
		self._font = font
		self._color = color

	def get_text(self) -> str:
		return self._text

	def change_text(self, new_text: str) -> None:
		self._text = new_text
		surface = sdlttf.TTF_RenderUTF8_Blended(self._font.get_ttf_font(), new_text.encode("utf-8"), self._color.to_tuple())
		tex = sdl2.SDL_CreateTextureFromSurface(self._renderer, surface)
		w = sdl2.c_int(surface.contents.w)
		h = sdl2.c_int(surface.contents.h)
		sdl2.SDL_FreeSurface(surface)
		sdl2.SDL_DestroyTexture(self._texture)
		self._texture = tex
		self.rectangle.w = w.value
		self.rectangle.h = h.value

	def change_color(self, new_color: Color) -> None:
		self._color = new_color
		self.change_text(self._text)

	def notification(self) -> None:
		pass

	def draw(self) -> None:
		dst = sdl2.SDL_Rect(self.rectangle.x, self.rectangle.y, self.rectangle.w, self.rectangle.h)
		sdl2.SDL_RenderCopy(self.renderer, self._texture, None, dst)
