from VisualComponent import VisualComponent
from Button import Button
from Color import Color
import sdl2
from Button import Button
from Application import Application
from typing import List
from Scene import Scene
from Key import Key

class KeyBoard():
	def __init__(self, scene : Scene) -> None:
		self.scene = scene
		font = Application().asset_manager.get("text")
		color : list[Color] = [Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("light_green")]
		buttonTitles: list[str] = ["1","2","3","4","5","6","7","8","9","0","q","w","e","r","t","y","u","i","o","p","a","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m","del","space"]
		text: list[int]	= [sdl2.SDLK_1, sdl2.SDLK_2, sdl2.SDLK_3, sdl2.SDLK_4, sdl2.SDLK_5, sdl2.SDLK_6, sdl2.SDLK_7, sdl2.SDLK_8, sdl2.SDLK_9, sdl2.SDLK_0, sdl2.SDLK_q, sdl2.SDLK_w, sdl2.SDLK_e, sdl2.SDLK_r, sdl2.SDLK_t, sdl2.SDLK_y, sdl2.SDLK_u, sdl2.SDLK_i, sdl2.SDLK_o, sdl2.SDLK_p, sdl2.SDLK_a, sdl2.SDLK_s, sdl2.SDLK_d, sdl2.SDLK_f, sdl2.SDLK_g, sdl2.SDLK_h, sdl2.SDLK_j, sdl2.SDLK_k, sdl2.SDLK_l, sdl2.SDLK_z, sdl2.SDLK_x, sdl2.SDLK_c, sdl2.SDLK_v, sdl2.SDLK_b, sdl2.SDLK_n, sdl2.SDLK_m, sdl2.SDLK_BACKSPACE, sdl2.SDLK_SPACE]
  
		for i in range(10):
			scene.visual_components.append(Key((Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2 - (Application().window_width // 20), 4 + (Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2 - (Application().window_width // 20), Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i], color[1], color[2], color[0], color[0], text[i], Application()._renderer))
		for i in range(10):
			scene.visual_components.append(Key((Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2, 4 + (Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2, Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i + 10], color[1], color[2], color[0], color[0], text[i + 10], Application()._renderer))
		for i in range(9):
			scene.visual_components.append(Key((Application().window_width // 20) * i + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20), 4 + (Application().window_width // 20) * i + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20), Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i + 20], color[1], color[2], color[0], color[0], text[i + 20], Application()._renderer))
		for i in range(8):
			scene.visual_components.append(Key((Application().window_width // 20) * (i + 1) + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 2, 4 + (Application().window_width // 20) * (i + 1) + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 2, Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i + 29], color[1], color[2], color[0], color[0], text[i + 29], Application()._renderer))
		scene.visual_components.append(Key((Application().window_width // 20) * 2 + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 3, 4 + (Application().window_width // 20) * 2 + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 3, (Application().window_width // 20) * 5, (Application().window_width // 20), font, buttonTitles[37], color[1], color[2], color[0], color[0], text[37], Application()._renderer))
		for i in range(38):
			scene.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, scene.visual_components[i])
			scene.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONUP, scene.visual_components[i])
	def draw(self) -> None:
		...
   
	def notification(self) -> None:
		...