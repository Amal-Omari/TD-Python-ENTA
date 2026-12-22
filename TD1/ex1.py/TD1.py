# TD1 - ENTA Laayoune
# Exercice 1
print("Bienvenue à L'ENTA LAAYOUNE")

# Exercice 2
age = 19
print(age)

# Exercice 3
a = 10
b = a
print(b)

# Exercice 4
nombre = int(input("Donner un nombre entier : "))
print(nombre)

# Exercice 5
ville = input("Donner votre ville de résidence : ")
print("Vous habitez à :", ville)

# Exercice 6
prenom = input("Donner votre prénom : ")
nom = input("Donner votre nom : ")
age = int(input("Donner votre âge : "))
print(f"Je m'appelle {prenom} {nom} et j'ai {age} ans.")

# Exercice 7
a = int(input("Donner a : "))
b = int(input("Donner b : "))
temp = a
a = b
b = temp
print("a =", a)
print("b =", b)

# Exercice 8
x = int(input("Donner x : "))
y = int(input("Donner y : "))
print("Somme :", x + y)
print("Différence :", x - y)
print("Produit :", x * y)
print("Quotient :", x / y)
print("Reste :", x % y)

# Exercice 9
km = float(input("Donner la distance en km : "))
metres = km * 1000
print("Distance en mètres :", metres)

# Exercice 10
celsius = float(input("Donner la température en Celsius : "))
fahrenheit = 9/5 * celsius + 32
print("Température en Fahrenheit :", fahrenheit)

# Exercice 11
longueur = float(input("Donner la longueur : "))
largeur = float(input("Donner la largeur : "))
aire = longueur * largeur
perimetre = 2 * (longueur + largeur)
print("Aire :", aire)
print("Périmètre :", perimetre)

# Exercice 12
n1 = float(input("Donner le 1er nombre : "))
n2 = float(input("Donner le 2ème nombre : "))
n3 = float(input("Donner le 3ème nombre : "))
n4 = float(input("Donner le 4ème nombre : "))
moyenne = (n1 + n2 + n3 + n4) / 4
print("Moyenne :", moyenne)

# Exercice 13
quantite = int(input("Donner la quantité achetée : "))
prix_unitaire = float(input("Donner le prix unitaire : "))
total = quantite * prix_unitaire
reduction = total * 0.15
prix_final = total - reduction
print("Prix total avant réduction :", total)
print("Montant de la réduction :", reduction)
print("Prix final à payer :", prix_final)

# Exercice 14
mad = float(input("Donner le montant en MAD : "))
taux = float(input("Donner le taux de conversion MAD -> EUR : "))
eur = mad * taux
print("Montant en EUR :", eur)
