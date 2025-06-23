from VisualComponent import VisualComponent
from Color import Color
from sdl2 import sdl2
from Label            import Label
from Application      import Application
from Event import Event
from ctypes import byref

class DigitalBox(VisualComponent):
  def __init__(self, x : int, y : int, w : int, h : int, font, text: str, background_color: Color, hovered_color: Color, border_color: Color, text_color: Color, event_type: int, renderer: sdl2.SDL_Renderer) -> None:
    super().__init__(x, y, w, h) 
    self.bg_color     = background_color
    self.hovered_color  = hovered_color
    self.border_color = border_color
    self.hover   = False
    self.text    = str()
    self.label = Label(x, y, font, text_color, self.text, Application()._renderer)
    sdl2.SDL_StartTextInput()
    
  def notification(self) -> None:
    if Event.get_type() == sdl2.DL_MOUSEBUTTONDOWN:
      mx, my = Event.getMouseClicX(), Event.getMouseClicY()
      mouse_point = sdl2.SDL_Point(mx, my)
      self.hover = bool(sdl2.SDL_PointInRect(byref(mouse_point), byref(self.rectangle)))
    
  def draw() -> None:
    ...

     