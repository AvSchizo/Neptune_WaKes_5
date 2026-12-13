import pygame
pygame.init()

from copy import deepcopy

import random


from math import pi, degrees, radians, atan, sin, cos, sqrt, ceil




from pointOnButton import pointOnButton
from pointOnRect import pointOnRect




# import foods
foods = {}
## steak
from foods.steak import foodClass
foods["steak"] = foodClass






from findIndex import findIndex



from grilltopColors import grilltopColors
def updateGrilltopColor(level=None):

	if level == None:
		top = pygame.Surface([140, 90], pygame.SRCALPHA)
	else:
		top = pygame.transform.scale(grilltop, [140, 90])

	for i, y in enumerate(range(90)):
		if level != None:
			y = level

		for x in range(140):


			distances = []
			for s in hotspots:
				dx = (s[0]-x)
				dy = (s[1]-y)
				# makes sure heat is between 0 and 30
				distances.append(max(0, min(30, s[2]-int(sqrt(dx**2+dy**2)/s[3]) )))
			avheat = max(0, min(30, int(sum(distances)) ))
			top.set_at([x, y], grilltopColors[avheat])

		if i > 0 and level != None:
			return pygame.transform.scale(top, [1400, 900])
		
	return pygame.transform.scale(top, [1400, 900])





# 0: mainmenu
gamestate = 0









screen = pygame.display.set_mode([1920, 1080], pygame.FULLSCREEN | pygame.SCALED)
clock = pygame.time.Clock()
fonts = {
	"mainmenu_title": pygame.font.Font("assets/fonts/SankofaDisplay-Regular.ttf", 200),
	"mainmenu_start": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
	"firstScreen_continue": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
	"firstScreen_quitText": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
	"neptunesdiag1": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 50),
	"mainScreen_elevenOmeter": pygame.font.Font("assets/fonts/Roboto-Italic-VariableFont_wdth,wght.ttf", 60),
	"mainScreen_foodpoison": pygame.font.Font("assets/fonts/Doto-VariableFont_ROND,wght.ttf", 60),
	"mainScreen_time": pygame.font.Font("assets/fonts/Doto-VariableFont_ROND,wght.ttf", 60),
	"mainScreen_quitting": pygame.font.Font("assets/fonts/LinuxLibertineCapitals-YOpa.ttf", 40),
}





fps_back = pygame.Surface([40, 10])
fps_back.fill("black")
fps_num = fonts["firstScreen_continue"].render(str(0), True, "white")




# main menu stuff
restartGame = pygame.event.custom_type()

maxQuitProgress = 60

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
maxPoison = 5000000
maxTime = 10000
maxHunger = 5000

foodInfoScale = 1/3
foodInfoSurf = pygame.transform.scale(pygame.image.load("assets/foodinfo.png").convert_alpha(), [s*foodInfoScale for s in [600, 500]])

## grid size is [0-139, 0-89]
hotspots = [
	# x, y, heat, distance divisor, direction, movespeed
]
for i in range(40):
	hotspots.append([random.randint(0, 139), random.randint(0, 89), 5, 1, random.randint(0, 7), 10])
directionmagnitudes = [
	[1, 0],
	[1, 1],
	[0, 1],
	[-1, 1],
	[-1, 0],
	[-1, -1],
	[0, -1],
	[1, -1]
]
def resetGrilltop(al=150):
	top = pygame.Surface([140, 90], pygame.SRCALPHA)
	top.fill([0, 0, 0, al])
	return pygame.transform.scale(top, [1400, 900])

mainscreen_background_original = pygame.image.load("assets/backgrounds/NWK5_background_2(1).png").convert_alpha()
msbgoScale = 1#screen.get_width()/mainscreen_background_original.get_width()
mainscreen_background_surf = mainscreen_background_original.subsurface(mainscreen_background_original.get_bounding_rect()).copy()
mainscreen_background_rect = mainscreen_background_surf.get_rect(bottomright=[s+i for i, s in enumerate(screen.get_size())])
if False:
	# for testing:
	mainscreen_background_rect = [0, 0]

mainscreen_background_upped = 0
mainscreen_background_maxUpped = 1760
mainscreen_background_moveDist = 100


class clickbarClass():

	def __init__(self):
		self.surf = pygame.image.load("assets/clickbar.png").convert_alpha()

	def getRect(self):
		return self.surf.get_rect(topleft=[mainscreen_background_rect.left+63, mainscreen_background_rect.top+809])

	def draw(self, scrn):
		scrn.blit(self.surf, self.getRect())
clickbar = clickbarClass()
clickbarDial = pygame.image.load("assets/clickbarDial.png").convert_alpha()


class switchClass():

	def __init__(self):
		self.on = False

		onorg = pygame.image.load("assets/lightswitch_on.png").convert_alpha()
		offorg = pygame.image.load("assets/lightswitch_off.png").convert_alpha()
		self.surfs = {
			True: onorg.subsurface(onorg.get_bounding_rect()).copy(),
			False: offorg.subsurface(offorg.get_bounding_rect()).copy(),
		}

	def getRect(self):
		return self.surfs[self.on].get_rect(center=[mainscreen_background_rect.left+175, mainscreen_background_rect.top+200])

	def draw(self, scrn):
		scrn.blit(self.surfs[self.on], self.getRect())
lightswitch = switchClass()



## whoever's talking
from dialogues import dialogues
dialogeOwner = "nept_waiting_1"
dialogueBox1 = pygame.Surface([1900, 400], pygame.SRCALPHA)
dialogueBox1.fill((0, 0, 0, 123))
dialogueBox2 = pygame.Surface([300, 300], pygame.SRCALPHA)
dialogueBox2.fill((0, 0, 0, 200))

from neptunesdiag import neptunesdiag1
neptunePFPs = []
neptunePFPs.append(pygame.transform.scale(pygame.image.load("assets/Neptune/pfp_1.png").convert_alpha(), [300]*2))




# fadeout
fadeoutSurf = pygame.Surface([1920, 1080], pygame.SRCALPHA)



# lose screen
## home
from buttons.loseScreen_home import loseScreen_home
loseScreen = loseScreen_home([screen.get_size()[0]/2+cos(radians(90+60))*mainmenu_buttonDist, 840-sin(radians(90+60))*mainmenu_buttonDist], fonts["mainmenu_start"])

## restart
from buttons.loseScreen_restart import loseScreen_restart
loseScreen = loseScreen_home([screen.get_size()[0]/2, 840+mainmenu_buttonDist], fonts["mainmenu_start"])

## quit
from buttons.loseScreen_quit import loseScreen_quit
loseScreen = loseScreen_home([screen.get_size()[0]/2+cos(radians(90-60))*mainmenu_buttonDist, 840-sin(radians(90-60))*mainmenu_buttonDist], fonts["mainmenu_start"])








currentFrame = 0
while True:

	currentFrame += 1

	for event in pygame.event.get():

		if event.type == pygame.QUIT:
			quit()



		if event.type == restartGame:
			gamestate = 2
			quittingProgress = 0
			dialogeOwner = None
			dialOn11 = False
			elevenMeter = 60*20
			foodpoisMeter = 0
			timeMeter = 0
			hunger = maxHunger
			foodSelectorEnabled = False
			foodHolding = None
			foodList = []
			foodID = 0
			for i in range(10):
				foodList.append(foods["steak"](foodID))
				foodID += 1
			grillpower = 5
			grilltopUpdateProg = None
			grilltop = resetGrilltop()
			grilltopRect = grilltop.get_rect(topleft=[53, mainscreen_background_rect.bottom-969])
			lightswitch.on = False
			gtTurnedon = currentFrame
			fadeoutAlpha3_1 = 10



		if gamestate == 0:

			if event.type == pygame.MOUSEBUTTONDOWN:
				if pointOnButton(event.pos, mainmenu_start):
					pygame.event.post(pygame.event.Event(restartGame, {}))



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

			if dialogeOwner == None:

				if event.type == pygame.KEYDOWN:

					pass

				if event.type == pygame.MOUSEBUTTONDOWN:
					
					if pointOnRect(pygame.mouse.get_pos(), lightswitch.getRect()) and event.button == 1:
						if lightswitch.on:
							lightswitch.on = False
							grilltop = resetGrilltop()
							grilltopUpdateProg = None
						else:
							lightswitch.on = True
							gtTurnedon = currentFrame

					if foodSelectorEnabled:

						if foodHolding == None:
							foodSubmission = None
							foodDowns = 0
							for i, f in enumerate(foodList):
								if f.onGrill == -1:
									rect = f.getSlideRect(mainscreen_background_rect, foodDowns)
									foodDowns += rect.height + 10
								else:
									rect = f.getGrillRect([grilltop, grilltopRect])
								if pointOnRect(mousePos, rect):
									if event.button == 1:
										foodHolding = i
										foodList[i].setGrabbed()
										break
									if event.button == 2:
										if pygame.mouse.get_pressed()[2]:
											# submitting!
											dats = f.submit()
											foodpoisMeter += dats[0]
											timeMeter += dats[1]
											if timeMeter < 0:
												timeMeter = 0
											elevenMeter += dats[2]
											if elevenMeter > 1200:
												elevenMeter = 1200
											hunger -= dats[3]
											foodSubmission = i
							if foodSubmission != None:
								foodList.pop(foodSubmission)

						elif event.button == 1:
							if foodList[foodHolding].placeable == 1:
								foodList[foodHolding].placin([grilltop, grilltopRect])
								foodHolding = None



			else:

				if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
					if dialogeOwner in ["nept_1_3"]:
						dialogeOwner = None
					else:
						dialogeOwner = list(dialogues.keys())[findIndex(dialogeOwner, list(dialogues.keys()))+1]









	# brain
	mousePos = pygame.mouse.get_pos()
	keysPressed = pygame.key.get_pressed()
	buttonsPressed = pygame.mouse.get_pressed()


	if gamestate == 0:

		if pointOnButton(mousePos, mainmenu_start):
			mainmenu_knob_angle = 60
		if pointOnButton(mousePos, mainmenu_quit):
			mainmenu_knob_angle = -60



	elif gamestate == 2:

		if keysPressed[pygame.K_ESCAPE]:
			quittingProgress += 1
		else:
			quittingProgress = 0
		if quittingProgress >= (maxQuitProgress):
			gamestate = 0
			continue

		if keysPressed[pygame.K_TAB]:
			foodSelectorEnabled = True
		else:
			foodSelectorEnabled = False
			if foodHolding != None:
				foodList[foodHolding].grabbed = False
			foodHolding = None

		# background
		wherewant = mainscreen_background_maxUpped
		whereare = mainscreen_background_upped*mainscreen_background_moveDist

		if keysPressed[pygame.K_SPACE] and foodHolding == None:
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
		# /background


		# grillcolor
		if lightswitch.on and (currentFrame-gtTurnedon)%300 == 0: # don't go lower than %90
			for s in hotspots:

				s[2] = max(0, min(30, int(grillpower*2) + random.randint(-1, 1) ))

				s[3] = 1/s[2]*25

				directionChange = random.randint(-1, 1)
				if s[4] == 0 and directionChange == -1:
					s[4] = 7
				elif s[4] == 7 and directionChange == 1:
					s[4] == 0
				else:
					s[4] += directionChange
				ms = [d*s[5] for d in directionmagnitudes[s[4]]]
				for i in range(2):
					if s[i] <= 0 and ms[i] < 0:
						s[i] = [139, 89][i]
					elif s[i] >= [139, 89][i] and ms[i] > 0:
						s[i] = 0
					else:
						s[i] += ms[i]

			grilltopUpdateProg = 0

		if lightswitch.on:
			if grilltopUpdateProg != None:
				grilltop = updateGrilltopColor(grilltopUpdateProg)
				if grilltopUpdateProg == 139:
					grilltopUpdateProg = None
				else:
					grilltopUpdateProg += 1
		else:
			grilltop = resetGrilltop()
			grilltopUpdateProg = None

		grilltopRect = grilltop.get_rect(topleft=[53, mainscreen_background_rect.bottom-969])
		# /grillcolor


		# dial changing
		if elevenMeter > 0 and dialOn11 and lightswitch.on:
			elevenMeter -= 1
			if elevenMeter <= 0:
				grillpower = 10
				dialOn11 = False
		if buttonsPressed[0] and pointOnRect(mousePos, clickbar.getRect()):

			if mousePos[0] <= 1490:
				grillpower = int((mousePos[0]-92)/140)+1
				dialOn11 = False

			elif mousePos[0] >= 1625 and mousePos[0] <= 1800 and elevenMeter >= 60*(20):
				grillpower = 12
				dialOn11 = True



		# foods
		for i, f in enumerate(foodList):
			f.update([grilltop, grilltopRect], mousePos, foodList, dialOn11)

		if len(foodList) <= 8:
			if dialOn11:
				foodList.append(foods[random.choice(["steak"])])
			else:
				foodList.append(foods[random.choice(list(foods.keys()))])



		if hunger <= 0:
			# win
			gamestate = 5
		elif foodpoisMeter >= maxPoison or timeMeter >= maxTime:
			# losing fadeout
			gamestate = 3



	# fadeout
	elif gamestate == 3:
		quittingProgress = 0
		foodSelectorEnabled = False
		if foodHolding != None:
			foodList[foodHolding].grabbed = False
		foodHolding = None
		fadeoutAlpha3_1 += 5
		if fadeoutAlpha3_1 > 255:
			gamestate = 4



	# lose screen
	elif gamestate == 4:
		pass





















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



	if gamestate in [2,3]:
		screen.blit(mainscreen_background_surf, mainscreen_background_rect)
		screen.blit(grilltop, grilltopRect)
		clickbar.draw(screen)
		if dialOn11:
			cbdR = 1700
		else:
			cbdR = (grillpower-1)*140+92+60
		screen.blit(clickbarDial, clickbarDial.get_rect(center=[ cbdR , clickbar.getRect().center[1]]))
		lightswitch.draw(screen)
		elevenOmeter = fonts["mainScreen_elevenOmeter"].render(str(elevenMeter), True, "salmon")
		screen.blit(elevenOmeter, elevenOmeter.get_rect(center=[1790, mainscreen_background_rect.top+355]))

		fptPer = round(foodpoisMeter/maxPoison*100)
		if fptPer >= 90:
			fptCol = "crimson"
		elif fptPer >= 50:
			fptCol = "darkgoldenrod1"
		else:
			fptCol = "chartreuse"
		screen.blit(fonts["mainScreen_foodpoison"].render(f"FOOD: {fptPer}%", True, fptCol), [400, mainscreen_background_rect.top+100])

		ttPer = round(timeMeter/maxTime*100)
		if ttPer >= 90:
			ttCol = "crimson"
		elif ttPer >= 50:
			ttCol = "darkgoldenrod1"
		else:
			ttCol = "chartreuse"
		screen.blit(fonts["mainScreen_time"].render(f"TIME: {ttPer}%", True, ttCol), [400, mainscreen_background_rect.top+200])

		foodlistDowns = 0
		for i, f in enumerate(foodList):
			foodlistDowns += f.draw(screen, mousePos, mainscreen_background_rect, foodlistDowns, foodSelectorEnabled, [grilltop, grilltopRect]) + 10


		foodlistDowns = 0
		if foodSelectorEnabled:
			for i, f in enumerate(foodList):
				if f.onGrill == -1:
					rect = f.getSlideRect(mainscreen_background_rect, foodlistDowns)
					foodlistDowns += rect.height + 10
				elif f.onGrill == 0:
					rect = f.getGrillRect([grilltop, grilltopRect])
				if pointOnRect(mousePos, rect):
					screen.blit(foodInfoSurf, foodInfoSurf.get_rect(midbottom=mousePos))


		if quittingProgress > 0:
			screen.blit(fonts["mainScreen_quitting"].render(f"QUITTING {round(quittingProgress/maxQuitProgress*100)}%", True, "cyan"), [0]*2)

		if dialogeOwner != None:

			if dialogeOwner in neptunesdiag1:
				speaker = neptunePFPs
				speachfont = fonts["neptunesdiag1"]
				pfp = 0
			else:
				speaker = None
				dialogeOwner = None

			if speaker != None:
			
				screen.blit(dialogueBox1, dialogueBox1.get_rect(center=[1920/2, 1080-(200+10)]))
				screen.blit(dialogueBox2, dialogueBox2.get_rect(center=[(10+50+150), 1080-(150+10+50)]))
				screen.blit(speaker[pfp], speaker[pfp].get_rect(center=[(10+50+150), 1080-(150+10+50)]))

				speach = speachfont.render(dialogues[dialogeOwner], True, "blue")
				screen.blit(speach, [410, 720])

		if gamestate == 3:
			fadeoutSurf.fill([0, 0, 0, fadeoutAlpha3_1])
			screen.blit(fadeoutSurf, fadeoutSurf.get_rect())






	# screen.blit(fps_back, [0]*2)
	# screen.blit(fps_num, [0]*2)


	pygame.display.update()
	dt = clock.tick(60)
	fps_num = fonts["firstScreen_continue"].render(str(int(1000/dt)), True, "white")