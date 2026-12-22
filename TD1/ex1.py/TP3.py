# TP3 - Boucles et chaînes
# Exercice 1 - Somme d'une série
N = int(input("Donner N : "))
while N <= 0:
    print("N doit être strictement positif.")
    N = int(input("Donner N : "))
somme = 0
for i in range(1, N + 1):
    somme = somme + 1 / i
print("S =", somme)

# Exercice 2 - Puissance
X = int(input("Donner X : "))
N = int(input("Donner N : "))
resultat = 1
for i in range(N):
    resultat = resultat * X
print(X, "^", N, "=", resultat)

# Exercice 3 - Nombre de chiffres
nombre = int(input("Donner un entier : "))
nombre = abs(nombre)
if nombre == 0:
    print("Nombre de chiffres : 1")
else:
    compteur = 0
    while nombre > 0:
        nombre = nombre // 10
        compteur = compteur + 1
    print("Nombre de chiffres :", compteur)

# Exercice 4 - Nombre parfait
n = int(input("Donner un entier positif : "))
somme = 0
for i in range(1, n):
    if n % i == 0:
        somme = somme + i
if somme == n:
    print(n, "est un nombre parfait.")
else:
    print(n, "n'est pas un nombre parfait.")

# Exercice 5 - Table de multiplication
N = int(input("Donner N : "))
for i in range(1, 11):
    print(N, "x", i, "=", N * i)

# Exercice 6 - Inverser une chaîne
chaine = input("Donner une chaîne : ")
inverse = ""
for c in chaine:
    inverse = c + inverse
print("Chaîne inversée :", inverse)

# Exercice 7 - Conversion en majuscules
chaine = input("Donner une chaîne : ")
resultat = ""
for c in chaine:
    resultat = resultat + c.upper()
print("En majuscules :", resultat)

# Exercice 8 - Fréquence d'un caractère
chaine = input("Donner une chaîne : ")
caractere = input("Donner un caractère : ")
compteur = 0
for c in chaine:
    if c == caractere:
        compteur = compteur + 1
print("Le caractère", caractere, "apparaît", compteur, "fois.")

# Exercice 9 - Palindrome
chaine = input("Donner une chaîne : ")
chaine_nettoyee = ""
for c in chaine:
    if c != " ":
        chaine_nettoyee = chaine_nettoyee + c.lower()
inverse = ""
for c in chaine_nettoyee:
    inverse = c + inverse
if chaine_nettoyee == inverse:
    print("C'est un palindrome.")
else:
    print("Ce n'est pas un palindrome.")

# Exercice 10 - Nombre fort
n = int(input("Donner un entier positif : "))
original = n
somme = 0
temp = n
while temp > 0:
    chiffre = temp % 10
    fact = 1
    for i in range(1, chiffre + 1):
        fact = fact * i
    somme = somme + fact
    temp = temp // 10
if somme == original:
    print(original, "est un nombre fort.")
else:
    print(original, "n'est pas un nombre fort.")

# Exercice 11 - Triangle d'astérisques
H = int(input("Donner H : "))
for i in range(1, H + 1):
    print("*" * i)

# Exercice 13 - Nombres premiers
N = int(input("Donner N : "))
print("Nombres premiers entre 2 et", N, ":")
for nombre in range(2, N + 1):
    est_premier = True
    for div in range(2, nombre):
        if nombre % div == 0:
            est_premier = False
            break
    if est_premier:
        print(nombre)

# Exercice 14 - Caractères uniques
chaine = input("Donner une chaîne : ")
resultat = ""
for c in chaine:
    if c not in resultat:
        resultat = resultat + c
print("Caractères uniques :", resultat)
