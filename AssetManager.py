from typing import Dict, Optional
from Asset import Asset

class AssetManager:
	assets: Dict[str, Asset] = {}

	@classmethod
	def add(cls, name: str, new_asset: Asset) -> None:
		if name not in cls.assets:
			cls.assets[name] = new_asset

	@classmethod
	def get(cls, name: str) -> Optional[Asset]:
		return cls.assets.get(name)

	@classmethod
	def dispose_all(cls) -> None:
		for asset in cls.assets.values():
			asset.close()
		cls.assets.clear()