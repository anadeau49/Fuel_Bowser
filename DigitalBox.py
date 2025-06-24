from VisualComponent import VisualComponent
from Color import Color
import sdl2
from Label            import Label
from Application      import Application
from Event import Event
import sdl2.sdlgfx as gfx
import sdl2.sdlttf as ttf

class DigitalBox(VisualComponent):
  def __init__(self, x : int, y : int, w : int, h : int, font, text: str, background_color: Color, hovered_color: Color, border_color: Color, text_color: Color) -> None:
    super().__init__(x, y, w, h) 
    self.bg_color = background_color
    self.ho_color = hovered_color
    self.br_color = border_color
    self.hover = False
    self.font = font
    self.text = str(" ")
    self.label = Label(x, y, font, text_color, self.text, Application()._renderer)
    
  def notification(self) -> None:
    if Event.get_type() == sdl2.SDL_MOUSEBUTTONDOWN:
      mx, my = Event.getMouseClicX(), Event.getMouseClicY()
      mouse_point = sdl2.SDL_Point(mx, my)
      self.hover = bool(sdl2.SDL_PointInRect(mouse_point, self.rectangle))
    w = ttf.c_int()
    h = ttf.c_int()
    if (self.hover and Event.get_type() == sdl2.SDL_TEXTINPUT):
      char = Event.get_text_input()
      texte = self.text + char
      ttf.TTF_SizeUTF8(self.font.get_ttf_font(), texte.encode("utf-8"), w, h)
      if char.isdigit():          
        if w.value <= self.rectangle.w:
          self.text += char
          self.label.change_text(self.text)
    elif self.hover and Event.get_type() == sdl2.SDL_KEYDOWN and Event.get_event_code() == sdl2.SDLK_BACKSPACE and self.text:
      self.text = self.text[:-1]
      self.label.change_text(self.text if self.text else " ")
    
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

      