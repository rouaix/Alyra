# dict classique
m = {}

if"LLM" not in m:
    m["LLM"] = []

m["LLM"].append("ChatGPT")
print(m)
print("On utilise ici un dict classique, verbeux et répétitif")

### Pour gagner en efficacité d'exécution et en lisibilité, on utilise defaultdict
from collections import defaultdict

m = defaultdict(list)

m["LLM"].append("ChatGPT")  
m["LLM"].append("MystralAI")
m["librairie"].append("Spacy")

print(m)