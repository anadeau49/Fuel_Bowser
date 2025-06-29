import sys
import sdl2
import sdl2.ext
import sdl2.sdlttf as sdlttf

from Singleton import Singleton
from AssetManager import AssetManager
from SceneManager import SceneManager
from Event import Event

class Application(metaclass=Singleton):
	def __init__(self):
		self.window_width = 1280
		self.window_height = 800
		sdl2.SDL_Init(sdl2.SDL_INIT_EVERYTHING)
		sdlttf.TTF_Init()
		self._window = sdl2.SDL_CreateWindow(b"Bowser", sdl2.SDL_WINDOWPOS_CENTERED, sdl2.SDL_WINDOWPOS_CENTERED, self.window_width, self.window_height, sdl2.SDL_WINDOW_SHOWN)
		self._renderer = sdl2.SDL_CreateRenderer(self._window, -1, sdl2.SDL_RENDERER_ACCELERATED | sdl2.SDL_RENDERER_PRESENTVSYNC)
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
			sdl2.SDL_SetRenderDrawColor(self._renderer, 0, 0, 50, 255)
			sdl2.SDL_RenderClear(self._renderer)
			self.scene_manager.get_active_scene().handle_refresh()
			self.scene_manager.get_active_scene().handle_update()
			sdl2.SDL_RenderPresent(self._renderer)
		self.stop()

	def stop(self) -> None:
		sdl2.SDL_DestroyRenderer(self._renderer)
		sdl2.SDL_DestroyWindow(self._window)
		self.asset_manager.get("littleText").close()
		self.asset_manager.get("text").close()
		self.asset_manager.get("title").close()
		self.asset_manager.dispose_all()
		sdlttf.TTF_Quit()
		sdl2.SDL_Quit()
		sys.exit(0)

	def get_screen_width(self) -> int:
		return self.window_width

	def get_screen_hight(self) -> int:
		return self.window_height
 