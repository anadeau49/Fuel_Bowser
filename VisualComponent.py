from abc import ABC, abstractmethod
import sdl2

from Observer import Observer

class VisualComponent(Observer, ABC):
	def __init__(self, x: int, y: int, w: int, h: int) -> None:
		self.rectangle = sdl2.SDL_Rect(x, y, w, h)

	def get_width(self) -> int:
		return self.rectangle.w

	def get_height(self) -> int:
		return self.rectangle.h

	def get_position(self) -> tuple[int, int]:
		return (self.rectangle.x, self.rectangle.y)

	def set_position(self, x: int, y: int) -> None:
		self.rectangle.x = x
		self.rectangle.y = y
  
	def dispose(self):
		pass

	@abstractmethod
	def draw(self) -> None:
		...