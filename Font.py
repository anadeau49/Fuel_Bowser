# font.py

import sdl2
import sdl2.sdlttf as sdlttf
from Asset import Asset


class Font(Asset):
	def __init__(self, filepath: str, size: int) -> None:
		self._font = sdlttf.TTF_OpenFont(filepath.encode("utf-8"), size)

	def __del__(self) -> None:
		if hasattr(self, "_font") and self._font:
			sdlttf.TTF_CloseFont(self._font)

	def get_ttf_font(self) -> sdlttf.TTF_Font:
		"""Return the underlying TTF_Font pointer."""
		return self._font

	def getType(self) -> str:
		return "Font"
