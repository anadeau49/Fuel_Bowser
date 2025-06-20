from enum import Enum
from typing import ClassVar, Dict, List, Optional
from Scene import Scene

class TransitType(Enum):
	TRANSIT = 1
	PUSH = 2
	POP = 3

class SceneManager:
	_scenes: ClassVar[Dict[str, Scene]] = {}
	_loaded_scenes: ClassVar[List[Scene]] = []
	_active_scene: ClassVar[Optional[Scene]] = None

	@classmethod
	def add_scene(cls, name: str, scene: Scene) -> None:
		if name not in cls._scenes:
			cls._scenes[name] = scene

	@classmethod
	def remove_scene(cls, name: str) -> None:
		if name in cls._scenes:
			del cls._scenes[name]

	@classmethod
	def _push_and_load_scene(cls, name: str) -> None:
		scene = cls._scenes.get(name)
		if scene is not None:
			scene.load()
			cls._loaded_scenes.append(scene)

	@classmethod
	def _pop_and_unload_scene(cls) -> None:
		if cls._loaded_scenes:
			scene = cls._loaded_scenes.pop()
			scene.unload()

	@classmethod
	def transition_to_scene(cls, transit_type: TransitType, name: str = "") -> None:
		if transit_type == TransitType.TRANSIT:
			cls._pop_and_unload_scene()
			cls._push_and_load_scene(name)
		elif transit_type == TransitType.PUSH:
			cls._push_and_load_scene(name)
		elif transit_type == TransitType.POP:
			cls._pop_and_unload_scene()
		if len(cls._loaded_scenes) > 0:
			cls._active_scene = cls._loaded_scenes[-1]
		else:
			cls._active_scene = None

	@classmethod
	def get_active_scene(cls) -> Optional[Scene]:
		return cls._active_scene
