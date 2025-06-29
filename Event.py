import sdl2
from EventsCode import EventsCode
import ctypes

class Event:
	_sdl_event = sdl2.SDL_Event()
	destination_buffer = ctypes.create_string_buffer(1)
 
	@staticmethod
	def poll() -> bool:
		return bool(sdl2.SDL_PollEvent(ctypes.byref(Event._sdl_event)))

	@staticmethod
	def get_type() -> int:
		return Event._sdl_event.type

	@staticmethod
	def get_window_event() -> int:
		return Event._sdl_event.window.event

	@staticmethod
	def get_char() -> int:
		return Event._sdl_event.key.keysym.sym

	@staticmethod
	def get_text_input() -> str:
		return Event.destination_buffer.value.decode('utf-8')

	@staticmethod
	def push(event_code: EventsCode, window_id: int = 242) -> None:
		if event_code:	
			Event._sdl_event.type = sdl2.SDL_USEREVENT
			Event._sdl_event.user.windowID = window_id
			Event._sdl_event.user.code = int(event_code)
			sdl2.SDL_PushEvent(Event._sdl_event)

	@staticmethod
	def get_event_code() -> int:
		return Event._sdl_event.user.code

	@staticmethod
	def get_finger_down() -> tuple[int, float, float, float, float]:
		"""Return (touchId, x, y, dx, dy) on SDL_FINGERDOWN."""
		tf = Event._sdl_event.tfinger
		return (tf.touchId, tf.x, tf.y, tf.dx, tf.dy)

	@staticmethod
	def get_finger_up() -> tuple[int, float, float, float, float]:
		"""Return (touchId, x, y, dx, dy) on SDL_FINGERUP."""
		tf = Event._sdl_event.tfinger
		return (tf.touchId, tf.x, tf.y, tf.dx, tf.dy)

	@staticmethod
	def get_finger_motion() -> tuple[int, float, float, float, float]:
		"""Return (touchId, x, y, dx, dy) on SDL_FINGERMOTION."""
		tf = Event._sdl_event.tfinger
		return (tf.touchId, tf.x, tf.y, tf.dx, tf.dy)

	@staticmethod
	def get_window_size(window) -> tuple[int,int]:
		w = sdl2.c_int()
		h = sdl2.c_int()
		sdl2.SDL_GetWindowSize(window, w, h)
		return (w.value, h.value)

	@staticmethod
	def getMouseClicX() -> int:
		return Event._sdl_event.button.x

	@staticmethod
	def getMouseClicY() -> int:
		return Event._sdl_event.button.y

	@staticmethod
	def setKey(char) -> None: 
		if len(char) == 5:
			char = ' '
		elif len(char) == 3:
			Event._sdl_event.type = sdl2.SDL_KEYDOWN
			sdl2.SDL_PushEvent(ctypes.byref(Event._sdl_event))
		elif len(char) == 4:
			Event._sdl_event.type = sdl2.SDLK_RETURN
			sdl2.SDL_PushEvent(ctypes.byref(Event._sdl_event))
		elif len(char) == 1:      
			raw = char.encode('utf-8') 
			source_buffer = ctypes.create_string_buffer(raw)
			Event._sdl_event.type = sdl2.SDL_TEXTINPUT
			ctypes.memset(Event.destination_buffer, 0, 1)
			ctypes.memmove(Event.destination_buffer, source_buffer, 1)
			sdl2.SDL_PushEvent(ctypes.byref(Event._sdl_event))
    