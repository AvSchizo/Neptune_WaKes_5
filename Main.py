import pygame
pygame.init()




# import foods
foods = {}
## steak
from foods.a_Base import foodClass
foods["steak"] = foodClass








screen = pygame.Surface([1920, 1080])
window = pygame.display.set_mode(screen.get_size(), pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)


while True:

	for event in pygame.event.get():

		if event.type == pygame.QUIT or event.type == pygame.KEYDOWN and event.key == pygame.K_q:
			quit()




	screen.fill("lavender")
	screen.blit(font.render(str(window.get_size()), True, "black"), (0,0))





	window.blit(screen, (0, 0))

	pygame.display.update()

	clock.tick(60)