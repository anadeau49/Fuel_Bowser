import sdl2
from VisualComponent import VisualComponent
from Color import Color
from Font import Font
from Event import Event
from Settings import settings
import sdl2.sdlttf as sdlttf

class Label(VisualComponent):
	def __init__(self, x: int, y: int, font: Font, color: Color, text: str, renderer: sdl2.SDL_Renderer, type : int, max, index) -> None:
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
		self.text = text
		self.font = font
		self._color = sdl_color
		self.type = type
		self.hover = False
		self.max = max
		self.index = index

	def get_text(self) -> str:
		return self.text

	def center_X(self, text : str, position_x : int, width : int) -> None:
		w = sdl2.c_int()
		h = sdl2.c_int()
		sdlttf.TTF_SizeUTF8(self.font.get_ttf_font(), text.encode("utf-8"), w, h)
		self.rectangle.x = position_x + (width - w.value) // 2


	def change_text(self, new_text: str, wrap_width: int = 0) -> None:
		self.text = new_text
		surface = sdlttf.TTF_RenderUTF8_Blended_Wrapped(self.font.get_ttf_font(), new_text.encode("utf-8"), self._color, wrap_width)
		tex = sdl2.SDL_CreateTextureFromSurface(self.renderer, surface)
		w = sdl2.c_int(surface.contents.w)
		h = sdl2.c_int(surface.contents.h)
		sdl2.SDL_FreeSurface(surface)
		sdl2.SDL_DestroyTexture(self._texture)
		self._texture = tex
		self.rectangle.w = w.value
		self.rectangle.h = h.value

	def change_color(self, new_color: Color) -> None:
		self._color = new_color
		self.change_text(self.text)

	def notification(self) -> None:
		if self.type == 1:
			if self.hover and Event.get_type() == sdl2.SDL_TEXTINPUT and len(self.text) < self.max and (Event.get_text_input().isdigit() or Event.get_text_input() == ','):
				char = Event.get_text_input()         
				self.text += char
				self.change_text(self.text)
			elif self.hover and Event.get_type() == sdl2.SDL_KEYDOWN and self.text:
				self.text = self.text[:-1]
				self.change_text(self.text if self.text else " ")
			elif Event.get_type() == sdl2.SDLK_RETURN:
				settings["box_texts"][self.index] = self.get_text()
				settings.save()
				self.hover = False
		if self.type == 2:
			if self.hover and Event.get_type() == sdl2.SDL_TEXTINPUT and len(self.text) < self.max:
				char = Event.get_text_input()         
				self.text += char
				self.change_text(self.text)
			elif self.hover and Event.get_type() == sdl2.SDL_KEYDOWN and self.text:
				self.text = self.text[:-1]
				self.change_text(self.text if self.text else " ")
			elif Event.get_type() == sdl2.SDLK_RETURN:
				settings["box_texts"][self.index] = self.get_text()
				settings.save()
				self.hover = False
    

	def draw(self) -> None:
		dst = sdl2.SDL_Rect(self.rectangle.x, self.rectangle.y, self.rectangle.w, self.rectangle.h)
		sdl2.SDL_RenderCopy(self.renderer, self._texture, None, dst)
  
	def dispose(self) -> None:
		if self._texture:
			sdl2.SDL_DestroyTexture(self._texture)
			self._texture = None
