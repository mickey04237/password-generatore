import random
caratteri = "qwertyuiopasdfghjklzxcvbnm123456789$%&-_§ù*=)(/1234567890"
lunghezza = int(input("da quanti caratteri vuoi la password?"))
password = ""
for n in range(lunghezza):
     carattere_casuale = random.choice(caratteri) 
     password += carattere_casuale
print("prova a usare:", password)