import sdl2
from VisualComponent import VisualComponent

class Image(VisualComponent):
	def __init__(self, x: int, y: int, w: int, h: int, texture: sdl2.SDL_Texture) -> None:
		super().__init__(x, y, w, h)
		self.texture = texture

	def notification(self) -> None:
		pass

	def draw(self, renderer: sdl2.SDL_Renderer) -> None:
		"""Draw the image’s texture to the screen."""
		dst_rect = sdl2.SDL_Rect(self.rectangle.x, self.rectangle.y, self.rectangle.w, self.rectangle.h)
		sdl2.SDL_RenderCopy(renderer, self.texture, None, dst_rect)
