import json, atexit, sys
from pathlib import Path

_PATH = Path(__file__).with_name("user_settings.json")

class AutoList(list):
	def __setitem__(self, i, v):
		super().__setitem__(i, v)
		settings.save()

_DEFAULTS = {"box_texts": AutoList([""] * 18)}

class Settings(dict):
	def __init__(self):
		super().__init__({"box_texts": AutoList(_DEFAULTS["box_texts"])})
		if _PATH.exists():
			try:
				self.update(json.loads(_PATH.read_text()))
			except json.JSONDecodeError:
				print("⚠  Corrupt settings file – using defaults", file=sys.stderr)

	def __setitem__(self, k, v):
		super().__setitem__(k, v)
		self.save()

	def save(self):
		_PATH.write_text(json.dumps(self, indent=2))

settings = Settings()
atexit.register(settings.save)   