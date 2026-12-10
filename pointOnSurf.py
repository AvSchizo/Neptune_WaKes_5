from pointOnRect import pointOnRect

def pointOnSurf(point, surf):

	if pointOnRect(point, surf.get_rect()):
		return True
	else:
		return False