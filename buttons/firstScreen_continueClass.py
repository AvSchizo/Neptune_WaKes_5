from buttons.buttonClass import buttonClass

stuffs = [
	["pink", [300, 100], [0, 0]],
	[(255, 150, 150), [280, 80], [0, 0]],
]

class firstScreen_continueClass(buttonClass):

	def __init__(self, pos, font=None):
		super().__init__(stuffs)

		self.pos = pos

		self.packs.append([font.render("CONTINUE?", True, "black"), [0, 0]])