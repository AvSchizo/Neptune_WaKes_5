import pygame
pygame.init()

from copy import deepcopy


from math import pi, degrees, radians, atan, sin, cos




from pointOnButton import pointOnButton




# import foods
foods = {}
## steak
from foods.steak import foodClass
foods["steak"] = foodClass





_ = []
for i in range(150):
	pass




# 0: mainmenu
gamestate = 0









screen = pygame.display.set_mode([1920, 1080], pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
fonts = {
	"mainmenu_title": pygame.font.Font("assets/fonts/SankofaDisplay-Regular.ttf", 200),
	"mainmenu_start": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
	"firstScreen_continue": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
	"firstScreen_quitText": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
}





fps_back = pygame.Surface([40, 10])
fps_back.fill("black")
fps_num = fonts["firstScreen_continue"].render(str(0), True, "white")




# main menu stuff
mainmenu_background = pygame.transform.scale(pygame.image.load("assets/backgrounds/MainMenu.jpg").convert_alpha(), [800*2.4, 533*2.4])

mainmenu_title = fonts["mainmenu_title"].render("Neptune WaKes 5", True, "blue")

mainmenu_buttonDist = 400

## start button
from buttons.mainmenu_startClass import mainmenu_startClass
mainmenu_start = mainmenu_startClass([screen.get_size()[0]/2+cos(radians(90+60))*mainmenu_buttonDist, 840-sin(radians(90+60))*mainmenu_buttonDist], fonts["mainmenu_start"])

## quit button
from buttons.mainmenu_quitClass import mainmenu_quitClass
mainmenu_quit = mainmenu_quitClass([screen.get_size()[0]/2+cos(radians(90-60))*mainmenu_buttonDist, 840-sin(radians(90-60))*mainmenu_buttonDist], fonts["mainmenu_start"])

## grill knob
mainmenu_knob_original = pygame.image.load("assets/grillknob.png").convert_alpha()
mainmenu_knob_surf = mainmenu_knob_original.subsurface(mainmenu_knob_original.get_bounding_rect())
mainmenu_knob_angle = 0
#



# first screen stuff
from buttons.firstScreen_continueClass import firstScreen_continueClass
firstScreen_continue = firstScreen_continueClass([s/2+(i*35) for i, s in enumerate(screen.get_size())], fonts["firstScreen_continue"])

firstScreen_quitText = fonts["firstScreen_quitText"].render("press Q to return", True, (255, 255, 255))
#



# main screen stuff
mainscreen_background_original = pygame.image.load("assets/backgrounds/NWK5_background_2(1).png").convert_alpha()
msbgoScale = 1#screen.get_width()/mainscreen_background_original.get_width()
mainscreen_background_surf = mainscreen_background_original.subsurface(mainscreen_background_original.get_bounding_rect()).copy()
mainscreen_background_rect = mainscreen_background_surf.get_rect(bottomright=[s+i for i, s in enumerate(screen.get_size())])
if False:
	# for testing:
	mainscreen_background_rect = [0, 0]

mainscreen_background_upped = 0
mainscreen_background_maxUpped = 1760
mainscreen_background_moveDist = 80

goinup = False
goindown = False






while True:

	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()


		if gamestate == 0:

			if event.type == pygame.MOUSEBUTTONDOWN:
				if pointOnButton(event.pos, mainmenu_start):
					gamestate = 2

			if event.type == pygame.MOUSEBUTTONDOWN:
				if pointOnButton(event.pos, mainmenu_quit):
					quit()


		elif gamestate == 1:

			if event.type == pygame.MOUSEBUTTONDOWN:
				if pointOnButton(event.pos, firstScreen_continue):
					gamestate = 2

			if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
				gamestate = 0


		elif gamestate == 2:

			if event.type == pygame.KEYDOWN:

				if event.key == pygame.K_ESCAPE:
					gamestate = 0






	# brain
	mousePos = pygame.mouse.get_pos()
	keysPressed = pygame.key.get_pressed()


	if gamestate == 0:

		if pointOnButton(mousePos, mainmenu_start):
			mainmenu_knob_angle = 60
		if pointOnButton(mousePos, mainmenu_quit):
			mainmenu_knob_angle = -60



	elif gamestate == 2:

		wherewant = mainscreen_background_maxUpped
		whereare = mainscreen_background_upped*mainscreen_background_moveDist

		if wherewant-whereare > mainscreen_background_moveDist and keysPressed[pygame.K_SPACE]:
			mainscreen_background_rect.bottom += mainscreen_background_moveDist
			mainscreen_background_upped += 1
		elif wherewant-(mainscreen_background_rect.bottom-1081) > 0 and keysPressed[pygame.K_SPACE]:
			mainscreen_background_rect.bottom += wherewant-whereare

		if mainscreen_background_upped > 0 and not keysPressed[pygame.K_SPACE]:
			mainscreen_background_rect.bottom -= mainscreen_background_moveDist
			mainscreen_background_upped -= 1

		# make sure background back to where it supposed to be
		if mainscreen_background_upped == 0 and mainscreen_background_rect.bottom != 1081:
			mainscreen_background_rect.bottom = 1081





















	screen.fill("lavender")



	# main menu
	if gamestate == 0:

		screen.blit(mainmenu_background, mainmenu_background.get_rect(center=[s/2 for s in screen.get_size()]))

		screen.blit(mainmenu_title, mainmenu_title.get_rect(center=[screen.get_width()/2, 200]))

		mmkr = pygame.transform.rotate(mainmenu_knob_surf, mainmenu_knob_angle)
		screen.blit(mmkr, mmkr.get_rect(center=[screen.get_width()/2, 840]))

		mainmenu_start.draw(screen)
		mainmenu_quit.draw(screen)



	if gamestate == 1:

		screen.blit(mainmenu_background, mainmenu_background.get_rect(center=[s/2 for s in screen.get_size()]))

		firstScreen_continue.draw(screen)
		screen.blit(firstScreen_quitText, firstScreen_quitText.get_rect(bottomright=[round(s-10) for s in screen.get_size()]))



	if gamestate == 2:
		screen.blit(mainscreen_background_surf, mainscreen_background_rect)






	screen.blit(fps_back, [0]*2)
	screen.blit(fps_num, [0]*2)


	pygame.display.update()
	dt = clock.tick(60)
	fps_num = fonts["firstScreen_continue"].render(str(int(1000/dt)), True, "white")