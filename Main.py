import pygame
pygame.init()




# import foods
foods = {}
## steak
from foods.steak import foodClass
foods["steak"] = foodClass




# 0: mainmenu
gamestate = 0







screen = pygame.Surface([1920, 1080])
window = pygame.display.set_mode(screen.get_size(), pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
fonts = {
	"mainmenu_title": pygame.font.Font(None, 36),
	"mainmenu_quitText": pygame.font.Font("fonts/LinuxLibertineCapitals-YOpa.ttf", 36),
}




# main menu stuff
mainmenu_quitText = fonts["mainmenu_quitText"].render("press Q to quit", True, "black")








while True:

	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()


		if gamestate == 0:

			if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
				pygame.event.post(pygame.event.Event(pygame.QUIT))












	screen.fill("lavender")

	screen.blit(mainmenu_quitText, mainmenu_quitText.get_rect(bottomright=[round(s-10) for s in screen.get_size()]))





	window.blit(screen, (0, 0))

	pygame.display.update()

	clock.tick(60)