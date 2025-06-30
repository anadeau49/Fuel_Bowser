from enum import IntEnum, auto

class EventsCode(IntEnum):
	PREVIOUS_SCENE = 32665
	OPEN_FILL_CAR_SCENE = auto()
	OPEN_FILL_BOWSER_SCENE = auto()
	OPEN_UTILITIES_SCENE = auto()
	OPEN_DRAIN_CAR_SCENE = auto()
	OPEN_DRAIN_BOWSER_SCENE = auto()
	OPEN_FUEL_SELECTION_SCENE = auto()
	OPEN_MANUAL_SCENE = auto()
	OPEN_VITALS_SCENE = auto()
	OPEN_EMPTY_HOSES_SCENE = auto()
	APPLY_SETTINGS = auto()
	SWITCH_FUEL = auto()
	RUN = auto()
	QUIT_GAME = auto()