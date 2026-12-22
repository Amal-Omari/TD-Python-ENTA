# TP04 - Structures de données
# PARTIE 1 - Listes - Ex1 Températures
temperatures = [36.8, 37.1, 37.5, 38.2, 37.9, 37.4]
print("Liste :", temperatures)
print("Première :", temperatures[0], "| Dernière :", temperatures[-1])
temperatures.append(37.2)
temperatures[1] = 37.0
temperatures.remove(38.2)
print("Après modifications :", temperatures)
print("Nombre :", len(temperatures))
print("Moyenne :", sum(temperatures) / len(temperatures))
print("Max :", max(temperatures), "| Min :", min(temperatures))

# Listes - Ex2 Fréquences
frequences = [72, 75, 80, 78, 85, 90, 76, 82]
nouvelle = int(input("Donner une nouvelle mesure : "))
frequences.append(nouvelle)
print("Après ajout :", frequences)
print("Croissant :", sorted(frequences))
print("Décroissant :", sorted(frequences, reverse=True))
print("Nombre de 80 :", frequences.count(80))
print("Moyenne :", sum(frequences) / len(frequences))

# Listes - Ex3 Équipements
equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"]
equip.append("Défibrillateur")
equip.remove("Scanner")
print("Équipements :", equip)
print("Total :", len(equip))

# Listes - Ex4 Deux patients
patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]
fusion = patient_A + patient_B
print("Fusion :", fusion)
print("Moyenne :", sum(fusion) / len(fusion))
print("Max :", max(fusion), "| Min :", min(fusion))

# PARTIE 2 - Tuples - Ex1 Patient
patient = ("P001", "Ahmed", 25, 1.75, 70.5)
print("Patient :", patient)
print("Nom :", patient[1], "| Âge :", patient[2])
print("Nombre d'éléments :", len(patient))
print("Tuple immuable, on ne peut pas le modifier.")

# Tuples - Ex2 ECG
resultat = ("ECG001", "Patient A", 78, "Normal")
identifiant, nom, frequence, res = resultat
print(identifiant, nom, frequence, res)
a = 10
b = 20
a, b = b, a
print("Après échange : a =", a, ", b =", b)

# Tuples - Ex3 Comparaison
appareil_1 = (72, 75, 78, 80)
appareil_2 = (74, 76, 79, 82)
print("Appareil 1 :", appareil_1)
print("Appareil 2 :", appareil_2)
print("Troisième :", appareil_1 + appareil_2)
print("Moyenne 1 :", sum(appareil_1) / len(appareil_1))
print("Moyenne 2 :", sum(appareil_2) / len(appareil_2))

# PARTIE 3 - Sets - Ex1 Patients
service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}
print("Les deux :", service_A.intersection(service_B))
print("Uniquement A :", service_A.difference(service_B))
print("Au moins un :", service_A.union(service_B))
print("Total distincts :", len(service_A.union(service_B)))

# Sets - Ex2 Doublons
ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]
ensemble = set(ID)
print("Uniques :", ensemble)
print("Nombre uniques :", len(ensemble))

# Sets - Ex3 Compétences
groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}
print("Communes :", groupe_A.intersection(groupe_B))
print("Propres à A :", groupe_A.difference(groupe_B))
print("Toutes :", groupe_A.union(groupe_B))

# PARTIE 4 - Dictionnaires - Ex1 Fiche patient
patient = {"id": "P001", "nom": "Ahmed", "age": 25, "taille": 1.75, "poids": 70.5, "groupe_sanguin": "O+"}
print("Nom :", patient["nom"])
patient["poids"] = 72.0
patient["sexe"] = "M"
del patient["taille"]
print(patient)
for cle, valeur in patient.items():
    print(cle, ":", valeur)

# Dictionnaires - Ex2 Équipements
equipements = {"ECG001": "Fonctionnel", "IRM001": "En maintenance", "SCN001": "Fonctionnel", "ECH001": "Hors service"}
print("État IRM001 :", equipements["IRM001"])
equipements["DEF001"] = "Fonctionnel"
equipements["ECH001"] = "En maintenance"
del equipements["SCN001"]
print(equipements)
print("Total :", len(equipements))

# Dictionnaires - Ex3 Constantes
constantes = {"temperature": 37.2, "frequence_cardiaque": 78, "frequence_respiratoire": 16, "saturation_oxygene": 98}
print("Température :", constantes["temperature"])
constantes["frequence_cardiaque"] = 82
constantes["pression_arterielle"] = "120/80"
print(constantes)

# Dictionnaires - Ex4 Plusieurs patients
patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}
print("Nom P002 :", patients["P002"]["nom"])
patients["P004"] = {"nom": "Salma", "age": 22, "temperature": 37.0}
patients["P001"]["age"] = 26
print(patients)
print("Total patients :", len(patients))

# PARTIE 5 - Strings - Ex1 Nettoyage
identifiant = "  p001-2026  "
nettoyee = identifiant.strip()
maj = nettoyee.upper()
final = maj.replace("-", "_")
print("Résultat final :", final)
print("Commence par P001 :", final.startswith("P001"))

# Strings - Ex2 Compte rendu
rapport = """Patient : Ahmed
Examen : ECG
Frequence cardiaque : 78
Resultat : Normal"""
print("Nombre de caractères :", len(rapport))
print("ECG apparaît :", rapport.count("ECG"), "fois")
print(rapport.replace("Normal", "À vérifier"))

# Strings - Ex3 Analyse phrase
phrase = input("Donner une phrase : ")
print("Majuscules :", phrase.upper())
print("Minuscules :", phrase.lower())
print("Nombre de caractères :", len(phrase))
mots = phrase.split()
print("Nombre de mots :", len(mots))
voyelles = "aeiouAEIOU"
nb_voyelles = 0
for c in phrase:
    if c in voyelles:
        nb_voyelles += 1
print("Nombre de voyelles :", nb_voyelles)
for m in mots:
    print(m)
