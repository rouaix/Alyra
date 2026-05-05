###Avec un dict les données sont triées et converties à la volée
d = {"b": 2, "a": 1, "c": 3}
d_tri = dict(sorted(d.items())) # pas un vrai ti "persistant"

print(d_tri) # {'a': 1, 'b': 2, 'c': 3}

### Avec OrderedDict les données sont triées et persistantes
from collections import OrderedDict 

d = {"b": 2, "a": 1, "c": 3}
d_ordonnee = OrderedDict(sorted(d.items())) # Ordre figé

print(d_ordonnee) # OrderedDict([('a', 1), ('b', 2), ('c', 3)])

# Ajout controlé d'éléments
d_ordonnee["aa"] = 1
print(d_ordonnee) # OrderedDict([('a', 1), ('b', 2), ('c', 3), ('aa', 0)])