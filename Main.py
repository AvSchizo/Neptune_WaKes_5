import pygame
pygame.init()



from pointOnButton import pointOnButton




# import foods
foods = {}
## steak
from foods.steak import foodClass
foods["steak"] = foodClass






# 0: mainmenu
gamestate = 0







screen = pygame.display.set_mode([1920, 1080], pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
fonts = {
	"mainmenu_title": pygame.font.Font("assets/fonts/SankofaDisplay-Regular.ttf", 200),
	"mainmenu_quitText": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 36),
	"mainmenu_start": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
}




# main menu stuff
mainmenu_title = fonts["mainmenu_title"].render("Neptune WaKes 5", True, "blue")
mainmenu_quitText = fonts["mainmenu_quitText"].render("press Q to quit", True, "black")

## start button
from buttons.mainmenu_startClass import mainmenu_startClass
mainmenu_start = mainmenu_startClass([screen.get_size()[0]/2, screen.get_size()[1]/2-50], fonts["mainmenu_start"])








while True:

	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()


		if gamestate == 0:

			if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
				pygame.event.post(pygame.event.Event(pygame.QUIT))

			if event.type == pygame.MOUSEBUTTONDOWN:
				if pointOnButton(event.pos, mainmenu_start):
					gamestate = 1












	screen.fill("lavender")



	# main menu
	if gamestate == 0:

		screen.blit(mainmenu_title, mainmenu_title.get_rect(center=[screen.get_width()/2, 200]))
		screen.blit(mainmenu_quitText, mainmenu_quitText.get_rect(bottomright=[round(s-10) for s in screen.get_size()]))
		mainmenu_start.draw(screen)






	pygame.display.update()

	clock.tick(60)