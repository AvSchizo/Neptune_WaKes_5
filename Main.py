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
	"firstScreen_quitText": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 36),
	"mainmenu_start": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
}




# main menu stuff
mainmenu_title = fonts["mainmenu_title"].render("Neptune WaKes 5", True, "blue")

## start button
from buttons.mainmenu_startClass import mainmenu_startClass
mainmenu_start = mainmenu_startClass([screen.get_size()[0]/2, screen.get_size()[1]/2], fonts["mainmenu_start"])

## quit button
from buttons.mainmenu_quitClass import mainmenu_quitClass
mainmenu_quit = mainmenu_quitClass([screen.get_size()[0]/2, screen.get_size()[1]/2+150], fonts["mainmenu_start"])
#



# first screen stuff
firstScreen_quitText = fonts["firstScreen_quitText"].render("press Q to quit", True, "black")
#






while True:

	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()


		if gamestate == 0:

			if event.type == pygame.MOUSEBUTTONDOWN:
				if pointOnButton(event.pos, mainmenu_start):
					gamestate = 1

			if event.type == pygame.MOUSEBUTTONDOWN:
				if pointOnButton(event.pos, mainmenu_quit):
					quit()


		elif gamestate == 1:

			if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
				pygame.event.post(pygame.event.Event(pygame.QUIT))












	screen.fill("lavender")



	# main menu
	if gamestate == 0:

		screen.blit(mainmenu_title, mainmenu_title.get_rect(center=[screen.get_width()/2, 200]))

		mainmenu_start.draw(screen)
		mainmenu_quit.draw(screen)



	if gamestate == 1:
		screen.blit(firstScreen_quitText, firstScreen_quitText.get_rect(bottomright=[round(s-10) for s in screen.get_size()]))







	pygame.display.update()

	clock.tick(60)