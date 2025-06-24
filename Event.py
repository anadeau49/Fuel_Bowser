import sdl2
from EventsCode import EventsCode
import ctypes

class Event:
	_sdl_event = sdl2.SDL_Event()

	@staticmethod
	def poll() -> bool:
		return bool(sdl2.SDL_PollEvent(Event._sdl_event))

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
		return Event._sdl_event.text.text.decode('utf-8')[0]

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
	def setKey(key_code: int, label_text: str = "") -> None:
		scancode = sdl2.SDL_GetScancodeFromKey(key_code)
		Event._sdl_event.type = sdl2.SDL_KEYDOWN
		Event._sdl_event.key.state = sdl2.SDL_PRESSED
		Event._sdl_event.key.repeat = 0
		Event._sdl_event.key.keysym.sym = key_code
		Event._sdl_event.key.keysym.scancode  = scancode
		Event._sdl_event.key.keysym.mod = 0
		sdl2.SDL_PushEvent(ctypes.byref(Event._sdl_event))
  
		Event._sdl_event.type = sdl2.SDL_KEYUP
		Event._sdl_event.key.state = sdl2.SDL_RELEASED
		sdl2.SDL_PushEvent(ctypes.byref(Event._sdl_event))

		if len(label_text) == 1:        
			Event._sdl_event.type = sdl2.SDL_TEXTINPUT
			raw = label_text.encode()[:31] 
			Event._sdl_event.text.text = raw + b'\0' * (32 - len(raw))
			sdl2.SDL_PushEvent(ctypes.byref(Event._sdl_event))
