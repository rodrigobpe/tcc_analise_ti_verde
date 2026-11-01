from enum import Enum

class ColorEnum(Enum):
	RED = "#d73027"
	ORANGE = "#fc8d59"
	YELLOW = "#fee08b"
	LIGHT_GREEN = "#91cf60"
	DARK_GREEN = "#1a9850"

	@classmethod
	def likert(cls) -> list:
		return [color.value for color in cls]
