from enum import Enum
from typing import ClassVar, Dict, List, Optional, Callable
from Scene import Scene
import sdl2

class TransitType(Enum):
	TRANSIT = 1
	PUSH = 2
	POP = 3

class SceneManager:
	_scenes: ClassVar[Dict[str, Callable[[], Scene]]] = {}
	_loaded_scenes: ClassVar[List[Scene]] = []
	_active_scene: ClassVar[Optional[Scene]] = None

	@classmethod
	def add_scene(cls, name: str, scene: Callable[[], Scene]) -> None:
		cls._scenes[name] = scene

	@classmethod
	def remove_scene(cls, name: str) -> None:
		cls._scenes.pop(name, None)

	@classmethod
	def _push_and_load_scene(cls, name: str) -> None:
		scene_factory = cls._scenes.get(name)
		scene = scene_factory()
		scene.load()
		cls._loaded_scenes.append(scene)
		cls._active_scene = scene
		scene.on_enter()

	@classmethod
	def _pop_and_unload_scene(cls) -> None:
		if cls._loaded_scenes:
			scene = cls._loaded_scenes.pop()
			scene.on_exit()
			scene.unload()

		cls._active_scene = cls._loaded_scenes[-1] if cls._loaded_scenes else None

	@classmethod
	def transition_to_scene(cls, transit_type: TransitType, name: str = "") -> None:
		if transit_type is TransitType.TRANSIT:
			cls._pop_and_unload_scene()
			cls._push_and_load_scene(name)
		elif transit_type is TransitType.PUSH:
			cls._push_and_load_scene(name)
		elif transit_type is TransitType.POP:
			cls._pop_and_unload_scene()
		sdl2.SDL_FlushEvents(sdl2.SDL_FIRSTEVENT, sdl2.SDL_LASTEVENT)
		if not sdl2.SDL_IsTextInputActive():
			sdl2.SDL_StartTextInput()

	@classmethod
	def get_active_scene(cls) -> Optional[Scene]:
		return cls._active_scene