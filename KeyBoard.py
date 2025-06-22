from VisualComponent import VisualComponent
from Button import Button
from Color import Color
import sdl2
from Button import Button
from Application import Application
from typing import List

class KeyBoard(VisualComponent):
	def __init__(self) -> None:
		super().__init__(0, Application().window_height // 2 , Application().window_width, Application().window_height // 2 )
		self.keys: List[VisualComponent] = []
		font = Application().asset_manager.get("text")
		color : list[Color] = [Application().asset_manager.get("white"), Application().asset_manager.get("navy")]
		buttonTitles: list[str] = ["1","2","3","4","5","6","7","8","9","0","q","w","e","r","t","y","u","i","o","p","a","s","d","f","g","h","j","k","l","z","x","c","v","b","n","m","space"]
		
		for i in range(10):
			self.keys.append(Button((Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2 - (Application().window_width // 20), 4 + (Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2 - (Application().window_width // 20), Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i], color[1], color[1], color[0], color[0], sdl2.SDL_KEYDOWN, Application()._renderer))
		for i in range(10):
			self.keys.append(Button((Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2, 4 + (Application().window_width // 20) * i + ((Application().window_width // 20) * 5), Application().window_height // 2, Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i + 10], color[1], color[1], color[0], color[0], sdl2.SDL_KEYDOWN, Application()._renderer))
		for i in range(9):
			self.keys.append(Button((Application().window_width // 20) * i + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20), 4 + (Application().window_width // 20) * i + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20), Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i + 20], color[1], color[1], color[0], color[0], sdl2.SDL_KEYDOWN, Application()._renderer))
		for i in range(7):
			self.keys.append(Button((Application().window_width // 20) * (i + 1) + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 2, 4 + (Application().window_width // 20) * (i + 1) + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 2, Application().window_width // 20, Application().window_width // 20, font, buttonTitles[i + 29], color[1], color[1], color[0], color[0], sdl2.SDL_KEYDOWN, Application()._renderer))
		self.keys.append(Button((Application().window_width // 20) * 2 + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 3, 4 + (Application().window_width // 20) * 2 + ((Application().window_width // 20) // 2) + ((Application().window_width // 20) * 5), Application().window_height // 2 + (Application().window_width // 20) * 3, (Application().window_width // 20) * 5, (Application().window_width // 20), font, buttonTitles[36], color[1], color[1], color[0], color[0], sdl2.SDL_KEYDOWN, Application()._renderer))
	def draw(self) -> None:
		for i in range(37):
			self.keys[i].draw()
   
	def notification(self) -> None:
		...