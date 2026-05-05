# les variables
"""
Les variables 
sont des conteneurs qui permettent de stocker des informations.
"""
nom ="Bowser"
age = 102
est_mechant = True
taille = 2.10

if 18 <= age < 100:
    print("Tu es majeur")
elif age >= 100:
    print("Tu es sorcier")
else:
    print("Tu es mineur")

# Exercice : Simuler un questionnaire qui boucle 3 fois
# Variable majuscule = constante
INVESTORS = 3
for c in range(0, INVESTORS):
    crypto = input("Quelle est votre crypto préférée ? ")
    invest = input("Quel montant souhaitez-vous investir ? ")
    print("Votre crypto préférée est " + crypto)
    print("Votre crypto préférée est ", crypto, "et vous souhaitez investir ", invest, "euros.")
    
    try: 
        invest = int(invest)
    except:
        print("Merci de saisir un montant valide.")
    else:
        print("Votre crypto préférée est ", crypto, "et vous souhaitez investir ", invest, "euros.")

# Les collections
ma_liste = [1,2,3,4] #Modifiable = Mutable
mon_dico = {"nom": "Mario", "age": 40, "est_mechant": False} #Modifiable = Mutable
mon_tuple = (10, 20, 30) #Non modifiable = Immutable

print(ma_liste[1])          # Accéder au 2ème élément de la liste
print(mon_dico["nom"])      # Accéder à la valeur associée à la clé "nom"
print(mon_tuple[2])         # Accéder au 3ème élément du tuple

# Les Focntions 
def bienvenue(nom):
    return f"Bonjour, {nom} bienvenue dans le mond emagique de Python"   
    # return f = retour formaté 

print(bienvenue("Mario"))

# Circonscrire le code exécutable - fponctionne sir inclus dans main
if __name__ == "__main__":
    print("Ce code est exécuté directement.")

