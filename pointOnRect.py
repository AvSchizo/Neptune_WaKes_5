def pointOnRect(point, rect, onsidescounting=True):
	onsides = [
		point[0] == rect[0],
		point[1] == rect[1],
		point[0] == rect[2]+rect[0],
		point[1] == rect[3]+rect[1],
	]
	insides = [
		point[0] > rect[0] and point[0] < rect[2]+rect[0],
		point[1] > rect[1] and point[1] < rect[1]+rect[3],
	]

	if (onsides[0] or onsides[2]) and insides[1] or (onsides[1] or onsides[3]) and insides[0]:
		if onsidescounting:
			return True
		else:
			return False

	if insides[0] and insides[1]:
		return True

	return False