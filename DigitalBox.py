from VisualComponent import VisualComponent
from Color import Color
import sdl2
from Label import Label
from Application import Application
from Event import Event
import sdl2.sdlgfx as gfx
from Settings import settings

class DigitalBox(VisualComponent):
  def __init__(self, x : int, y : int, w : int, h : int, font, text: str, background_color: Color, hovered_color: Color, border_color: Color, text_color: Color, type, max, index) -> None:
    super().__init__(x, y, w, h) 
    self.bg_color = background_color
    self.ho_color = hovered_color
    self.br_color = border_color
    self.hover = False
    self.font = font
    self.text = str(" ")
    self.type = type
    self.index = index
    self.label = Label(x, y + 5, font, text_color, self.text, Application()._renderer, type, max, index)
    
  def notification(self) -> None:
    if Event.get_type() == sdl2.SDL_MOUSEBUTTONDOWN:
      mx, my = Event.getMouseClicX(), Event.getMouseClicY()
      mouse_point = sdl2.SDL_Point(mx, my)
      if sdl2.SDL_PointInRect(mouse_point, self.rectangle) and self.hover is False:
        self.hover = True
        self.label.hover = True
      elif sdl2.SDL_PointInRect(mouse_point, self.rectangle) and self.hover is True:
        self.hover = False
        self.label.hover = False
        settings["box_texts"][self.label.index] = self.label.get_text()
        settings.save()

    
  def draw(self) -> None:
    col = self.ho_color if self.hover else self.bg_color
    r, g, b, a = col.to_tuple()
    sdl2.SDL_SetRenderDrawBlendMode(Application()._renderer, sdl2.SDL_BLENDMODE_BLEND)
    x1 = self.rectangle.x
    y1 = self.rectangle.y
    x2 = x1 + self.rectangle.w
    y2 = y1 + self.rectangle.h
    radius = 10  
    gfx.roundedBoxRGBA(Application()._renderer, x1, y1, x2, y2, radius, r, g, b, a)  
    br, bg, bb, ba = self.br_color.to_tuple()
    gfx.roundedRectangleRGBA(Application()._renderer, x1, y1, x2, y2, radius, br, bg, bb, ba)
    self.label.draw()   
    
  def dispose(self) -> None:
    self.label.dispose()