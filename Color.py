import sdl2
from Asset import Asset

class Color(Asset):
	def __init__(self, r: int, g: int, b: int, a: int = 255) -> None:
		self._sdl_color = sdl2.SDL_Color(r, g, b, a)

	def get_sdl_color(self) -> sdl2.SDL_Color:
		"""Return the underlying SDL_Color."""
		return self._sdl_color

	def to_tuple(self) -> tuple[int, int, int, int]:
		"""Return (r, g, b, a) as a Python tuple."""
		c = self._sdl_color
		return (c.r, c.g, c.b, c.a)

	def getType(self) -> str:
		return "Color"
