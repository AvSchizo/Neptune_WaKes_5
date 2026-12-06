def pointOnButton(pos, button):

	lowestx, highestx = [button.pos[0]]*2
	lowesty, highesty = [button.pos[1]]*2

	for pack in button.packs:
		size = pack[0].get_size()
		offset = pack[1]

		stooped = button.pos[0] - size[0]/2 + offset[0]
		if stooped < lowestx:
			lowestx = stooped

		stooped = button.pos[0] + size[0]/2 + offset[0]
		if stooped > highestx:
			highestx = stooped


		stooped = button.pos[1] - size[1]/2 + offset[1]
		if stooped < lowesty:
			lowesty = stooped

		stooped = button.pos[1] + size[1]/2 + offset[1]
		if stooped > highesty:
			highesty = stooped


	if (pos[0]>=lowestx and pos[0]<=highestx) and (pos[1]>=lowesty and pos[1]<=highesty):
		return True
	else:
		return False