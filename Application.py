import sys
import sdl2
import sdl2.ext

from Singleton import SingletonMeta
from AssetManager import AssetManager
from SceneManager import SceneManager
from Event import Event

class Application(metaclass=SingletonMeta):
	def __init__(self, width: int, height: int, title: str = "Bowser"):
		sdl2.SDL_Init(sdl2.SDL_INIT_VIDEO)
		self._window = sdl2.SDL_CreateWindow(
			title.encode("utf-8"),
			sdl2.SDL_WINDOWPOS_CENTERED,
			sdl2.SDL_WINDOWPOS_CENTERED,
			width,
			height,
			sdl2.SDL_WINDOW_FULLSCREEN | sdl2.SDL_WINDOW_SHOWN
		)
		self._renderer = sdl2.SDL_CreateRenderer(
			self._window, 
			-1, 
			sdl2.SDL_RENDERER_ACCELERATED | sdl2.SDL_RENDERER_PRESENTVSYNC
		)
		self.asset_manager = AssetManager()
		self.scene_manager = SceneManager()
		self._running = False

	def start(self) -> None:
		self._running = True
		while self._running:
			while Event.poll():
				et = Event.get_type()
				if et == sdl2.SDL_QUIT:
					self._running = False
				else:
					self.scene_manager.get_active_scene().handle_event()
			sdl2.SDL_SetRenderDrawColor(self._renderer, 0, 0, 0, 255)
			sdl2.SDL_RenderClear(self._renderer)
			self.scene_manager.get_active_scene().handle_refresh()
			sdl2.SDL_RenderPresent(self._renderer)
		self.stop()

	def stop(self) -> None:
		sdl2.SDL_DestroyRenderer(self._renderer)
		sdl2.SDL_DestroyWindow(self._window)
		sdl2.SDL_Quit()
		sys.exit(0)
