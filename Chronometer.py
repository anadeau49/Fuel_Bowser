import time

class Chronometer:
	"""High-resolution timer for measuring elapsed time in seconds."""
	def __init__(self) -> None:
		self.reset()

	def reset(self) -> None:
		"""Restart the chronometer."""
		self._start = time.perf_counter()

	def get_delta_time(self) -> float:
		"""
		Return the time elapsed (in seconds) since the last reset (or since creation),
		without resetting the timer.
		"""
		return time.perf_counter() - self._start