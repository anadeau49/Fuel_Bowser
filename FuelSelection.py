from Scene import Scene
from Application import Application
from Color import Color
from Image import Image
import sdl2.sdlttf as sdlttf
from Label import Label
import sdl2
from Hud import Hud
from KeyBoard import KeyBoard
from DigitalBox import DigitalBox
from typing import List
from Button import Button
from EventsCode import EventsCode
from Settings import settings
from SceneManager import TransitType
import sdl2
from Event import Event

class FuelSelection(Scene):
	def __init__(self):
		super().__init__()
		self.boxes: List[DigitalBox] = []
	def load(self) -> None:
		self.keyboard = KeyBoard(self)
		self.hud = Hud(self)
		w = sdl2.c_int()
		h = sdl2.c_int()
		font = Application().asset_manager.get("text")
		font2 = Application().asset_manager.get("title")
		font3 = Application().asset_manager.get("littleText")
		return_arrow = Application().asset_manager.get("return_arrow")
		color : list[Color] = [Application().asset_manager.get("white"), Application().asset_manager.get("navy"), Application().asset_manager.get("light_green")]
		self.box1 = DigitalBox(20,180,70,30, font3, " ", color[1], color[2], color[0], color[0], 1, 5, 0)
		self.box2 = DigitalBox(20,220,70,30, font3, " ", color[1], color[2], color[0], color[0], 1, 5, 1)
		self.box3 = DigitalBox(20,260,70,30, font3, " ", color[1], color[2], color[0], color[0], 1, 5, 2)
		self.box4 = DigitalBox(120,180,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 3)
		self.box5 = DigitalBox(120,220,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 4)
		self.box6 = DigitalBox(120,260,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 5)
		self.box7 = DigitalBox(520,180,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 6)
		self.box8 = DigitalBox(520,220,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 7)
		self.box9 = DigitalBox(520,260,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 8)
		self.box10 = DigitalBox(800,180,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 9)
		self.box11 = DigitalBox(800,220,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 10)
		self.box12 = DigitalBox(800,260,250,30, font3, " ", color[1], color[2], color[0], color[0], 2, 17, 11)
		self.box13 = DigitalBox(1080,180,150,30, font3, " ", color[1], color[2], color[0], color[0], 2, 10, 12)
		self.box14 = DigitalBox(1080,220,150,30, font3, " ", color[1], color[2], color[0], color[0], 2, 10, 13)
		self.box15 = DigitalBox(1080,260,150,30, font3, " ", color[1], color[2], color[0], color[0], 2, 10, 14)
		self.box16 = DigitalBox(400,180,80,30, font3, " ", color[1], color[2], color[0], color[0], 1, 6, 15)
		self.box17 = DigitalBox(400,220,80,30, font3, " ", color[1], color[2], color[0], color[0], 1, 6, 16)
		self.box18 = DigitalBox(400,260,80,30, font3, " ", color[1], color[2], color[0], color[0], 1, 6, 17)
		self.visual_components.append(self.box1)
		self.visual_components.append(self.box2)
		self.visual_components.append(self.box3)
		self.visual_components.append(self.box4)
		self.visual_components.append(self.box5)
		self.visual_components.append(self.box6)
		self.visual_components.append(self.box7)
		self.visual_components.append(self.box8)
		self.visual_components.append(self.box9)
		self.visual_components.append(self.box10)
		self.visual_components.append(self.box11)
		self.visual_components.append(self.box12)
		self.visual_components.append(self.box13)
		self.visual_components.append(self.box14)
		self.visual_components.append(self.box15)
		self.visual_components.append(self.box16)
		self.visual_components.append(self.box17)
		self.visual_components.append(self.box18)
		self.boxes.append(self.box1)
		self.boxes.append(self.box2)
		self.boxes.append(self.box3)
		self.boxes.append(self.box4)
		self.boxes.append(self.box5)
		self.boxes.append(self.box6)
		self.boxes.append(self.box7)
		self.boxes.append(self.box8)
		self.boxes.append(self.box9)
		self.boxes.append(self.box10)
		self.boxes.append(self.box11)
		self.boxes.append(self.box12)
		self.boxes.append(self.box13)
		self.boxes.append(self.box14)
		self.boxes.append(self.box15)
		self.boxes.append(self.box16)
		self.boxes.append(self.box17)
		self.boxes.append(self.box18)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box1)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box1.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box1.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box2)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box2.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box2.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box3)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box3.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box3.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box4)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box4.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box4.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box5)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box5.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box5.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box6)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box6.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box6.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box7)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box7.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box7.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box8)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box8.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box8.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box9)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box9.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box9.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box10)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box10.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box10.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box11)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box11.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box11.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box12)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box12.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box12.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box13)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box13.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box13.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box14)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box14.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box14.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box15)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box15.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box15.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box16)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box16.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box16.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box17)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box17.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box17.label)
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.box18)
		self.event_dispatcher.bind(sdl2.SDL_TEXTINPUT, self.box18.label)
		self.event_dispatcher.bind(sdl2.SDL_KEYDOWN, self.box18.label)
		sdlttf.TTF_SizeUTF8(font2.get_ttf_font(), "SELECTION".encode("utf-8"), w, h)
		self.visual_components.append(Label((Application().window_width - w.value) // 2, 80, font2, color[0], "SELECTION", Application()._renderer, 0, 0, None))
		self.visual_components.append(Label(20, 150, font, color[0], "Car # :", Application()._renderer, 0, 0, None))
		self.visual_components.append(Label(120, 150, font, color[0], "Fuel Type :", Application()._renderer, 0, 0, None))
		self.visual_components.append(Label(400, 150, font, color[0], "(lb/l) :", Application()._renderer, 0, 0, None))
		self.visual_components.append(Label(520, 150, font, color[0], "Driver :", Application()._renderer, 0, 0, None))
		self.visual_components.append(Label(800, 150, font, color[0], "Serie :", Application()._renderer, 0, 0, None))
		self.visual_components.append(Label(1080, 150, font, color[0], "Track :", Application()._renderer, 0, 0, None))
		self.visual_components.append(Button(15,720,10,700,59,39,font, " ", color[1], color[1], color[1], color[1], EventsCode.PREVIOUS_SCENE, Application()._renderer))
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONDOWN, self.visual_components[-1])
		self.event_dispatcher.bind(sdl2.SDL_MOUSEBUTTONUP, self.visual_components[-1])
		self.visual_components.append(Image(15,720,59,39,return_arrow.get_texture()))
		for bx in self.boxes:
			bx.label.change_text(settings["box_texts"][bx.index])
  
	def handleMouseClick(self) -> None:
		for idx, bx in enumerate(self.boxes):
			if bx.hover:
				self.boxes.pop(idx)    
				for other in self.boxes:  
					if other.hover == True:
						other.hover = False
						other.label.hover = False
						settings["box_texts"][other.label.index] = other.label.get_text()
						settings.save()
				self.boxes.append(bx)          
				break
	
	def unload(self) -> None:
		self.event_dispatcher.clear()
		self.hud.dispose()
		for comp in self.visual_components:
			comp.dispose()
		self.visual_components.clear()
		self.boxes.clear()

	def handle_event(self) -> None:
		if Event.get_type() == sdl2.SDL_USEREVENT:
			if Event.get_event_code() == EventsCode.PREVIOUS_SCENE:
				Application().scene_manager.transition_to_scene(TransitType.TRANSIT, "Menu")
		self.handleMouseClick()
		self.event_dispatcher.notify()

	def handle_update(self) -> None:
		self.hud.update()

	def handle_refresh(self) -> None:
		for component in self.visual_components:
			component.draw()