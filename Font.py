import sdl2.sdlttf as sdlttf
from Asset import Asset


class Font(Asset):
	def __init__(self, filepath: str, size: int) -> None:
		self._font = sdlttf.TTF_OpenFont(filepath.encode("utf-8"), size)

	def close(self) -> None:
		if self._font:
			sdlttf.TTF_CloseFont(self._font)
			self._font = None

	def get_ttf_font(self) -> sdlttf.TTF_Font:
		return self._font

	def getType(self) -> str:
		return "Font"
