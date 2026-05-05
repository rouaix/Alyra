from collections import Counter

texte = "anticonstitutionnellement"
compte = Counter(texte)

print(compte)                   # Compte le nombre d'itérations de chaque lettre dans le texte
print(compte['a'])              # 1
print(compte.most_common(2))    # [('n',5),('t',5)]
