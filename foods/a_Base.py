import pygame

class baseFoodClass():

	def __init__(self, diffStats={"timescaling": 1.25,}):

		self.stats = {

			"progress": 0,
			# maxProgress are subject to change in sub-classes
			"maxProgress": 100,

			"cookPenalty": 1,
			"timePenalty": 1,

			# on a scale of 0 to 30, goes from 0's RGB (0 to 1 scale) at (1, 0, 0), to 50's (.5, .5, 0), to 100's (0, 1, 0) etc.
			"color": 0,

			# progress increase by max(cooktime-colorDiff, 0)*cookScale
			# colorDiff takes the average color of the area on the grill the food occupies, then finds the average distance from self.color and that color if just found
			"cooktime": 1,
			"cookScale": 1,

			"time": 0,

			"covered": [
				[1, 1, 1, 1, 1, 1, 1],
				[1, 1, 1, 1, 1, 1, 1],
				[1, 1, 1, 1, 1, 1, 1],
				[1, 1, 1, 1, 1, 1, 1],
				[1, 1, 1, 1, 1, 1, 1],
				[1, 1, 1, 1, 1, 1, 1],
				[1, 1, 1, 1, 1, 1, 1],
			],

			"badfoodPenalty": 1/2,

			"collisionRect": pygame.rect([100, 100]),

		}

		self.stats["desiredTime"] = self.stats["maxProgress"]/(self.stats["cooktime"]*self.stats["cookScale"])*diffStats["timescaling"]


		for key in diffStats.keys():
			self.stats[key] = diffStats[key]



	def update(self):

		pass



	def submit(self):

		badfood = max(self.stats["maxProgress"]-self.stats["progress"], 0)*self.stats["cookPenalty"]
		badtime = self.stats["time"]-self.stats['desiredTime']+badfood*self.stats["badfoodPenalty"]
		if badtime <= 0:
			timepen = 1
		else:
			timepen = self.stats["timePenalty"]

		return [
			badfood,
			badtime*timepen
		]