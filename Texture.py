import sdl2
import sdl2.sdlimage as sdlimage
from Asset import Asset
from Application import Application

class Texture(Asset):
	def __init__(self, filepath: str) -> None:
		surface = sdlimage.IMG_Load(filepath.encode("utf-8"))
		self._texture = sdl2.SDL_CreateTextureFromSurface(Application()._renderer, surface)
		sdl2.SDL_FreeSurface(surface)
		w = sdl2.c_int()
		h = sdl2.c_int()
		sdl2.SDL_QueryTexture(self._texture, None, None, w, h)
		self._width = w.value
		self._height = h.value

	def get_texture(self) -> sdl2.SDL_Texture:
		return self._texture

	def get_width(self) -> int:
		return self._width

	def get_height(self) -> int:
		return self._height

	def getType(self) -> str:
		return "Texture"

	def close(self) -> None:
		if self._texture:
			sdl2.SDL_DestroyTexture(self._texture)
			self._texture = None
   
	def __del__(self):
		self.close()
