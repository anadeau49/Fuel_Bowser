import sdl2
from VisualComponent import VisualComponent
from Application import Application
from ctypes import byref

class Image(VisualComponent):
	def __init__(self, x: int, y: int, w: int, h: int, texture_ptr) -> None:
		super().__init__(x, y, w, h)
		self.texture = texture_ptr

	def notification(self) -> None:
		pass

	def draw(self) -> None:
		sdl2.SDL_RenderCopy(Application()._renderer, self.texture, None, byref(self.rectangle))
  
	def dispose(self) -> None:
		self.texture = None
