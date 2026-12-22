# TP02 - Conditions if/else
# Exercice 1 - Carré ou rectangle
longueur = float(input("Donner la longueur : "))
largeur = float(input("Donner la largeur : "))
if longueur == largeur:
    print("C'est un carré")
else:
    print("C'est un rectangle non carré")

# Exercice 2 - Pair ou Impair
n = int(input("Donner un entier : "))
if n % 2 == 0:
    print("Pair")
else:
    print("Impair")

# Exercice 3 - Valeur absolue
X = int(input("Donner X : "))
if X < 0:
    print("Valeur absolue :", -X)
else:
    print("Valeur absolue :", X)

# Exercice 4 - Majeur
age = int(input("Donner votre âge : "))
if age >= 18:
    print("Personne majeure")
else:
    print("Personne mineure")

# Exercice 5 - Note valide
note = float(input("Donner une note : "))
if note >= 0 and note <= 20:
    print("Note valide")
else:
    print("Note invalide, elle doit être entre 0 et 20")

# Exercice 6 - Divisible
A = int(input("Donner A : "))
B = int(input("Donner B : "))
if A % B == 0:
    print("A est divisible par B")
else:
    print("A n'est pas divisible par B")

# Exercice 7 - La plus âgée
nom1 = input("Donner le nom 1 : ")
age1 = int(input("Donner l'âge 1 : "))
nom2 = input("Donner le nom 2 : ")
age2 = int(input("Donner l'âge 2 : "))
nom3 = input("Donner le nom 3 : ")
age3 = int(input("Donner l'âge 3 : "))
if age1 >= age2 and age1 >= age3:
    print("La plus âgée :", nom1)
elif age2 >= age1 and age2 >= age3:
    print("La plus âgée :", nom2)
else:
    print("La plus âgée :", nom3)

# Exercice 8 - Plus grand
max = int(input("Donner le 1er entier : "))
x = int(input("Donner le 2ème entier : "))
if x > max:
    max = x
x = int(input("Donner le 3ème entier : "))
if x > max:
    max = x
x = int(input("Donner le 4ème entier : "))
if x > max:
    max = x
print("Le plus grand est :", max)

# Exercice 9 - Majuscule / Minuscule
c = input("Donner un caractère : ")
if c >= 'A' and c <= 'Z':
    print("Lettre majuscule")
elif c >= 'a' and c <= 'z':
    print("Lettre minuscule")
else:
    print("Autre caractère")

# Exercice 10 - Voyelle ou consonne
lettre = input("Donner une lettre : ")
if lettre == 'a' or lettre == 'e' or lettre == 'i' or lettre == 'o' or lettre == 'u' or lettre == 'A' or lettre == 'E' or lettre == 'I' or lettre == 'O' or lettre == 'U':
    print("Voyelle")
else:
    print("Consonne")

# Exercice 11 - Jour de la semaine
n = int(input("Donner un entier entre 0 et 6 : "))
if n == 0:
    print("Dimanche")
elif n == 1:
    print("Lundi")
elif n == 2:
    print("Mardi")
elif n == 3:
    print("Mercredi")
elif n == 4:
    print("Jeudi")
elif n == 5:
    print("Vendredi")
elif n == 6:
    print("Samedi")
else:
    print("Erreur : valeur hors intervalle")

# Exercice 12 - Equation ax² + bx + c = 0
a = float(input("Donner a : "))
b = float(input("Donner b : "))
c = float(input("Donner c : "))
if a == 0:
    if b == 0:
        if c == 0:
            print("Infinité de solutions")
        else:
            print("Pas de solution")
    else:
        print("Solution : x =", -c / b)
else:
    delta = b * b - 4 * a * c
    if delta > 0:
        x1 = (-b - delta ** 0.5) / (2 * a)
        x2 = (-b + delta ** 0.5) / (2 * a)
        print("Deux solutions :", x1, "et", x2)
    elif delta == 0:
        x = -b / (2 * a)
        print("Solution double :", x)
    else:
        print("Pas de solution réelle")
