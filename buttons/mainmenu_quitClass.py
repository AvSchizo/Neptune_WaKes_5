from buttons.buttonClass import buttonClass

stuffs = [
	[[0]*4, [120, 60], [0, 0]],
]

class mainmenu_quitClass(buttonClass):

	def __init__(self, pos, font=None):
		super().__init__(stuffs)

		self.pos = pos

		self.packs.append([font.render("QUIT", True, "orange"), [0, 0]])