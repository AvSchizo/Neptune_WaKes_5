import pygame
from grilltopColors import grilltopColors
from findIndex import findIndex
from math import sqrt


def findColorDist(daCol, col):
	# daCol is average color found, col is food's color

	if daCol[0] > 0:
		# reds
		daTotal = daCol[0]+(255-daCol[1])+255
	elif daCol[1] > 0:
		# greens
		daTotal = daCol[1]+(255-daCol[2])
	else:
		# blues
		daTotal = daCol[2]

	if col[0] > 0:
		# reds
		tot = col[0]+(255-col[1])+255
	elif col[1] > 0:
		# greens
		tot = col[1]+(255-col[2])
	else:
		# blues
		tot = col[2]

	return abs(daTotal-tot)


class baseFoodClass():

	def __init__(self, diffStats={"timescaling": 1.25,}):
			
		self.progress = 0
		self.cookScale = 1/10
		self.time = 0

		self.stats = {

			"maxProgress": 12000,

			"cookPenalty": 1,
			"timePenalty": 1,

			# the grilltopColors index for desired color
			"color": (0, 0, 0),

			# progress increase by max(cooktime-colorDiff, 0)*cookScale
			# colorDiff takes the average color of the area on the grill the food occupies, then finds the average distance from self.color and that color if just found
			"cooktime": 100,

			"badfoodPenalty": 1/2,

			"collisionRect": pygame.Rect([0, 0, 100, 100]),

			"meterBuild": 100,

		}

		self.stats["desiredTime"] = self.stats["maxProgress"]/(self.stats["cooktime"])*diffStats["timescaling"]


		for key in diffStats.keys():
			self.stats[key] = diffStats[key]


		self.surf = pygame.Surface(self.stats["collisionRect"].size, pygame.SRCALPHA)
		self.surf.fill([0, 0, 0, 100])



	def update(self, top):

		if self.progress < self.stats["maxProgress"]:
			self.progress += round(max(self.stats["cooktime"]-(findColorDist(self.overColor(top), self.stats["color"])), 0)*self.cookScale)
		if self.progress > self.stats["maxProgress"]:
			self.progress = self.stats["maxProgress"]

		self.time += 1



	def overColor(self, top):

		# looking at colouuurs
		avcoolor = []
		for i in range(self.stats["collisionRect"].width):
			for e in range(self.stats["collisionRect"].height):

				x = self.stats["collisionRect"].x+i
				y = self.stats["collisionRect"].y+e

				avcoolor.append(list(top.get_at([x, y])))

		for i, _ in enumerate(avcoolor):
			avcoolor[i].pop(-1)

		een = [
			sum([o[0] for o in avcoolor])/len(avcoolor),
			sum([o[1] for o in avcoolor])/len(avcoolor),
			sum([o[2] for o in avcoolor])/len(avcoolor),
		]

		return een



	def submit(self):

		badfood = max(self.stats["maxProgress"]-self.stats["progress"], 0)*self.stats["cookPenalty"]
		badtime = self.stats["time"]-self.stats['desiredTime']+badfood*self.stats["badfoodPenalty"]
		if badtime <= 0:
			timepen = 1
		else:
			timepen = self.stats["timePenalty"]

		return [
			badfood,
			badtime*timepen,
			self.stats["meterBuild"]
		]



	def draw(self, scrn, pos):
		scrn.blit(self.surf, pos)