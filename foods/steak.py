from foods.a_Base import baseFoodClass

stats = {
	"timescaling": 1.25,
	"biRef" : "steak.png",
	"biScale" : 5/8,
	"siScale" : 3/4,
	"maxProgress": 120000,
	"collisionRect": [200, 100],
}

class foodClass(baseFoodClass):

	def __init__(self, id):
		super().__init__(stats)
		self.id = id