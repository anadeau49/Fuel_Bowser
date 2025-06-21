import sdl2
from VisualComponent import VisualComponent
from Application import Application
from ctypes import byref

class Image(VisualComponent):
	def __init__(self, x: int, y: int, w: int, h: int, texture: sdl2.SDL_Texture) -> None:
		super().__init__(x, y, w, h)
		self.texture = texture

	def notification(self) -> None:
		pass

	def draw(self) -> None:
		"""Draw the image’s texture to the screen."""
		sdl2.SDL_RenderCopy(Application()._renderer, self.texture, None, byref(self.rectangle))
