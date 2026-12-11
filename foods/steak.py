from foods.a_Base import baseFoodClass

stats = {"timescaling": 1.25}

class foodClass(baseFoodClass):

	def __init__(self):
		super().__init__(stats)