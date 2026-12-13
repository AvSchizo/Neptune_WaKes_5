import pygame
from grilltopColors import grilltopColors
from findIndex import findIndex
from math import sqrt
from copy import deepcopy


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

	def __init__(self, diffStats={"timescaling": 2,}):
			
		self.progress = 0
		self.time = 0
		# -1: on slide, 0: on grill
		self.onGrill = -1
		self.grabbed = False

		self.stats = {

			"maxProgress": 1000,

			"cookPenalty": 1,
			"timePenalty": 1,

			# the grilltopColors index for desired color
			"color": (178, 76, 0),
			"cookScale": 1/1,

			# progress increase by max(cooktime-colorDiff, 0)*cookScale
			# colorDiff takes the average color of the area on the grill the food occupies, then finds the average distance from self.color and that color if just found
			"cooktime": 100,
			"elvScale": 2,

			"badfoodPenalty": 1/100,

			"collisionRect": [100, 100],

			"meterBuild": 100,
			"hungerLessen": 100,

		}

		for key in diffStats.keys():
			self.stats[key] = diffStats[key]


		self.stats["desiredTime"] = self.stats["maxProgress"]/(self.stats["cooktime"]*self.stats["cookScale"])*diffStats["timescaling"]


		self.collisionRect = pygame.Surface(self.stats["collisionRect"]).get_rect()

		self.moveSurf = pygame.Surface(self.collisionRect.size, pygame.SRCALPHA)
		self.moveSurf.fill([0, 0, 0, 100])

		self.collisionSurf = pygame.Surface(self.collisionRect.size, pygame.SRCALPHA)
		self.collisionSurf.fill([100]*4)

		self.bigImg = pygame.image.load(f"assets/foods/{self.stats["biRef"]}")
		self.bigImg = pygame.transform.scale(self.bigImg, [s*self.stats["biScale"] for s in self.bigImg.get_size()])
		self.surf = pygame.transform.scale(self.bigImg, [s*self.stats["siScale"] for s in self.bigImg.get_size()])
		self.cookked = self.surf.copy()

		self.selectableSurfs = [self.bigImg.copy(), self.surf.copy()]
		for i, s in enumerate(self.selectableSurfs):
			for x in range(s.get_width()):
				for y in range(s.get_height()):
					cool = list(s.get_at([x, y]))
					if cool[3] == 0:
						continue
					for e in range(3):
						cool[e] = min(cool[e]+25, 255)
					cool[3] = 100
					s.set_at([x, y], cool)

		for x in range(self.cookked.get_width()):
			for y in range(self.cookked.get_height()):
				cool = list(self.cookked.get_at([x, y]))
				if cool[3] > 0:
					cool[2] = min(255, cool[2]+100)
				self.cookked.set_at([x, y], cool)



	def update(self, grill, mousePos, foodlist, elvmeter):

		if self.grabbed:
			self.movinRect = self.collisionRect.copy()
			self.movinRect.center = mousePos
			if self.movinRect.left >= grill[1].left and self.movinRect.top >= grill[1].top and self.movinRect.bottom <= grill[1].bottom and self.movinRect.right <= grill[1].right:
				rectCol = False
				for r in foodlist:
					if r.id == self.id:
						continue
					ea = r.collisionRect
					if not (self.movinRect.left > ea.right or self.movinRect.right < ea.left or self.movinRect.bottom < ea.top or self.movinRect.top > ea.bottom):
						rectCol = True
						break
				if rectCol:
					# "red" state
					self.placeable = 0
				else:
					# on grill
					self.placeable = 1
			else:
				# "red" state
				self.placeable = 0


			if self.placeable == 0:
				self.moveSurf.fill([200, 0, 0, 100])
			elif self.placeable == 1:
				self.moveSurf.fill([0, 200, 0, 100])
			else:
				self.moveSurf.fill([255, 200, 255, 100])


		elif self.onGrill == 0:

			if self.progress < self.stats["maxProgress"]:
				if elvmeter:
					elvAdd = self.stats["elvScale"]
				else:
					elvAdd = 1
				self.progress += round(max(self.stats["cooktime"]-(findColorDist(self.overColor(grill[0]), self.stats["color"])), 0)*self.stats["cookScale"]*elvAdd)
			if self.progress > self.stats["maxProgress"]:
				self.progress = self.stats["maxProgress"]

			self.time += 1



	def getSlideRect(self, back, downs):
		return self.bigImg.get_rect(midtop=[1755, back.bottom-1000+downs])



	def getGrillRect(self, grill):
		rec = self.collisionRect.copy()
		rec.x += grill[1].x
		rec.y += grill[1].y
		return rec



	def placin(self, grill):
		rec = self.movinRect.copy()
		rec.x -= grill[1].x
		rec.y -= grill[1].y
		self.collisionRect = rec
		self.grabbed = False
		self.onGrill = 0



	def overColor(self, top):

		# looking at colouuurs
		avcoolor = []
		for i in range(self.collisionRect.width):
			for e in range(self.collisionRect.height):

				x = self.collisionRect.x+i
				y = self.collisionRect.y+e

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

		badfood = round(max(self.stats["maxProgress"]-self.progress, 0)*self.stats["cookPenalty"])
		badtime = self.time-self.stats['desiredTime']+badfood*self.stats["badfoodPenalty"]
		if badtime <= 0:
			timepen = 1
		else:
			timepen = self.stats["timePenalty"]
		# print(f"timdiff: {self.time-self.stats['desiredTime']}")
		# print(f"food: {badfood*self.stats["badfoodPenalty"]}")
		# print(f"sub: {self.time-self.stats['desiredTime']+badfood*self.stats["badfoodPenalty"]}")
		# print(f"total: {round(badtime*timepen)}")

		return [
			badfood,
			round(badtime*timepen),
			self.stats["meterBuild"],
			self.stats["hungerLessen"],
		]



	def setGrabbed(self):
		self.grabbed = True



	def draw(self, scrn, pos, back, downs, selectable, grill):

		# on the slide
		if self.onGrill == -1:
			if selectable:
				scrn.blit(self.selectableSurfs[0], self.getSlideRect(back, downs))
			else:
				scrn.blit(self.bigImg, self.getSlideRect(back, downs))

		# on grill
		elif self.onGrill == 0:
			if self.progress >= self.stats["maxProgress"]:
				scrn.blit(self.cookked, self.cookked.get_rect(center=self.getGrillRect(grill).center))
			elif selectable:
				scrn.blit(self.selectableSurfs[1], self.selectableSurfs[1].get_rect(center=self.getGrillRect(grill).center))
			else:
				scrn.blit(self.surf, self.surf.get_rect(center=self.getGrillRect(grill).center))

			if selectable:
				scrn.blit(self.collisionSurf, self.getGrillRect(grill))


		if self.grabbed:
			scrn.blit(self.moveSurf, self.movinRect)


		if self.onGrill == -1:
			return self.bigImg.get_height()
		else:
			return -10