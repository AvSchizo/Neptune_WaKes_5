import pygame

class buttonClass():

	def __init__(self, stuffs):

		self.packs = []

		for big in stuffs:
			surf = pygame.Surface(big[1], pygame.SRCALPHA)
			if big[0] != None:
				surf.fill(big[0])
			self.packs.append([surf, big[2]])



	def draw(self, scrn):

		for pack in self.packs:

			surf, offset = pack
			rect = surf.get_rect(center=[self.pos[i]+offset[i] for i in [0, 1]])

			scrn.blit(surf, rect)