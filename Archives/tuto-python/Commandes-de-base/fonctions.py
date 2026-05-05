
### *args = arguments positionnels multiples
### **kwargs = arguments nommés dynamiquement multiples

def description(crypto, *cours,**infos):
    print(f"Cryptomonnaie : {crypto}")
    print("Cours : ", cours)
    for cle, valeur in infos.items():
        print(f"{cle} : {valeur}")

description("Bitcoin", 30000, 31000, 32000, capitalisation="600 milliards USD", fondateur="Satoshi Nakamoto")   

# Fonction imbriquée
def multiplier_par(facteur):
    def multiplier(x):
        return x * facteur
    return multiplier

mult2 = multiplier_par(2)
print(mult2(10))  # Affiche 20

# Type hinting
def ajouter(a: int, b: int) -> int:
    return a + b
