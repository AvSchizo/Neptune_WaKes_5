from buttons.buttonClass import buttonClass

stuffs = [
	[[0]*4, [160, 60], [0, 0]],
]

class mainmenu_startClass(buttonClass):

	def __init__(self, pos, font=None):
		super().__init__(stuffs)

		self.pos = pos

		self.packs.append([font.render("START", True, "orange"), [0, 0]])