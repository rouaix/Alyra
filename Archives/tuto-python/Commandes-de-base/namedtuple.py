#Au lieu d'écrire
coord = ("x","y")
print(coord[0]) 

###
print("Et maintenant avec namedtuple")
###

#On écrira
from collections import namedtuple
coord = namedtuple("Coordonnées",["x","y"])
c = coord(10,20)
print(c.x)  
print(c.y)