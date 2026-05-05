### Avec l'utilisation standard de 'list" en Python
file = []

# Ajouts à la fin
file.append("Bitcoin")
file.append("Ethereum") 
file.append("BNB")
print("File avec list :", file)

# Retrait du premier élément
crypto_servie = file.pop(0)
print("Servi :", crypto_servie)
print("Reste dans la file :", file)

### Avec deque()

# Ajout à la la fin
file.append("Bitcoin")
file.append("Ethereum") 
file.append("BNB")
print("File avec deque :", file)

# Retrait du premier élément
crypto_servie = file.popleft()
print("Servi :", crypto_servie)
print("Reste dans la file :", file)