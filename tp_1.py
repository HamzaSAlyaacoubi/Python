import math

donnees = [ 
    ("Sara", "Math", 12, "G1"), 
    ("Sara", "Info", 14, "G1"), 
    ("Ahmed", "Math", 9, "G2"), 
    ("Adam", "Chimie", 18, "G1"), 
    ("Sara", "Math", 11, "G1"),    
    ("Bouchra", "Info", "abc", "G2"),  
    ("", "Math", 10, "G1"),  
    ("Yassine", "Info", 22, "G2"),   
    ("Ahmed", "Info", 13, "G2"), 
    ("Adam", "Math", None, "G1"),  
    ("Sara", "Chimie", 16, "G1"), 
    ("Adam", "Info", 7, "G1"), 
    ("Ahmed", "Math", 9, "G2"),   
    ("Hanan", "Physique", 15, "G3"),    
    ("Hanan", "Math", 8, "G3"), 
] 
 
# Chaque enregistrement est un tuple : (nom, matiere, note, groupe)
# La fonctin valider(enregistrement) pour valider un seul ligne (tuple)

# Écrire une fonction valider(enregistrement) qui renvoie (True, "") si la ligne est valide, 
# sinon (False, "raison : note/nom/matière erronés"). 
# Validité : nom non vide, matière non vide, groupe non vide, note numérique, note dans 
# [0, 20].
def valider(enregistrement) :
    validity = [True, ""]
    if (enregistrement[0] == "") :
        validity[1] = "raison : nom"
        
    if (enregistrement[1] == "") :
        if validity[1] == "" :
            validity[1] += "raison : matiere"
        else : validity[1] += "/matiere"
     
    if not isinstance(enregistrement[2], (int, float)) or enregistrement[2] < 0 or enregistrement[2] > 20 :
        if validity[1] == "" :
            validity[1] += "raison : note"
        else : validity[1] += "/note"
        
    if (enregistrement[3] == "") :
        if validity[1] == "" :
            validity[1] += "raison : groupe"
        else : validity[1] += "/groupe"
        
    if validity[1] != "" :
        validity[0] = False
        validity[1] += " errones"
          
    return validity
  
for i, donnee in enumerate(donnees) :
    validity = valider(donnee)
    print(f"{i+1}. {validity}")
    
    
# • Diviser les données dans 3 structures différentes : 
#   valides : liste des tuples nettoyés (note convertie en float, etc.) 
print("============ Valides ==============")
valides = []
for donnee in donnees :
    validity = valider(donnee)
    if validity == [True, ''] :
        new_donnee = (donnee[0], donnee[1], float(donnee[2]), donnee[3])
        valides.append(new_donnee)
        
print(valides)
#   erreurs : liste de dictionnaires {"ligne": enregistrement, "raison": "..."}
print("============ Erreurs ==============") 
erreurs = []
for donnee in donnees :
    validity = valider(donnee)
    if validity != [True, ''] :
        new_erreur = ({f"ligne: {donnee},{validity[1]}"})
        erreurs.append(new_erreur)
        
print(erreurs)
#   doublons_exact : set des enregistrements répétés exactement (même tuple)
print("============ Non Doublons ==============") 
doublons_exact = set()
non_doublons = set()
for donnee in donnees :
    validity = valider(donnee)
    if validity == [True, ''] :
        if donnee in non_doublons:
            doublons_exact.add(donnee)
        else:
            non_doublons.add(donnee)
print(non_doublons)
print("============ Doublons Exacts ==============") 
print(doublons_exact)

# 2- Structuration

# Matiers
print("============ Matieres Enseigner ==============") 
matiers = set()
for enregistrement in donnees :
    matiers.add(enregistrement[1])

print(matiers)

# Organisation hierarchique
dict = {}
for i, donnee in enumerate(non_doublons) :
    dict[i] = {'nom' : donnee[0],
            'matiere' : donnee[1],
            'note' : donnee[2],
            'groupe' : donnee[3]
            }
print(dict)

## Filtrer les matieres par Etudiant
for key, values in dict.items() :
    if values['nom'] == 'Hanan' :
        print(values['matiere'])
## Filtrer les notes par Matiere
for key, values in dict.items() :
    if values['matiere'] == 'Info' :
        print(values['note'])
## Filtrer les etudiant par Groupe
etudiant_par_groupe = set()
for key, values in dict.items() :
    if values['groupe'] == 'G1' :
        etudiant_par_groupe.add(values['nom'])
print(etudiant_par_groupe)

# 3- Calcule et Statistique
# Calcule de moyenne
sum = 0
length = len(non_doublons)
for donnee in non_doublons :
    sum += donnee[2]
moyenne = sum/length
print(moyenne)



print("============ PARTIE 3 : CALCULS ET STATISTIQUES =============")

# -----------------------------
# 1️⃣ Somme récursive
# -----------------------------
def somme_recursive(liste):
    if len(liste) == 0:
        return 0
    return liste[0] + somme_recursive(liste[1:])


# -----------------------------
# 2️⃣ Moyenne basée sur récursivité
# -----------------------------
def moyenne_recursive(liste):
    if len(liste) == 0:
        return 0
    return somme_recursive(liste) / len(liste)


# -----------------------------
# 3️⃣ Organisation hiérarchique
# -----------------------------
etudiants = {}

for nom, matiere, note, groupe in valides:

    if nom not in etudiants:
        etudiants[nom] = {}

    if matiere not in etudiants[nom]:
        etudiants[nom][matiere] = []

    etudiants[nom][matiere].append(note)


# -----------------------------
# 4️⃣ Calcul des moyennes
# -----------------------------
for nom, matieres in etudiants.items():

    print(f"\nEtudiant : {nom}")

    toutes_notes = []

    for matiere, notes in matieres.items():

        moy_matiere = moyenne_recursive(notes)
        print(f"  {matiere} : {round(moy_matiere, 2)}")

        toutes_notes.extend(notes)

    moy_generale = moyenne_recursive(toutes_notes)
    print(f"  Moyenne generale : {round(moy_generale, 2)}")

print("============ PARTIE 4 : ANALYSE AVANCEE ==============")

# Structure des alertes
alertes = {
    "doublons_meme_matiere": [],
    "profil_incomplet": [],
    "groupe_faible": [],
    "ecart_important": []
}

# -------------------------------------------------
# 1️⃣ Construire structure hiérarchique étudiants
# -------------------------------------------------

etudiants = {}
groupes = {}
toutes_matieres = set()

for nom, matiere, note, groupe in valides:

    # Matières distinctes
    toutes_matieres.add(matiere)

    # Structure étudiants
    if nom not in etudiants:
        etudiants[nom] = {}

    if matiere not in etudiants[nom]:
        etudiants[nom][matiere] = []

    etudiants[nom][matiere].append(note)

    # Structure groupes
    if groupe not in groupes:
        groupes[groupe] = []

    groupes[groupe].append(note)

# -------------------------------------------------
# 2️⃣ Étudiants avec plusieurs notes même matière
# -------------------------------------------------

for nom, matieres in etudiants.items():
    for matiere, notes in matieres.items():
        if len(notes) > 1:
            alertes["doublons_meme_matiere"].append((nom, matiere))

# -------------------------------------------------
# 3️⃣ Profils incomplets
# -------------------------------------------------

for nom, matieres in etudiants.items():
    if set(matieres.keys()) != toutes_matieres:
        alertes["profil_incomplet"].append(nom)

# -------------------------------------------------
# 4️⃣ Groupes avec moyenne faible
# -------------------------------------------------

def somme_recursive(liste):
    if len(liste) == 0:
        return 0
    return liste[0] + somme_recursive(liste[1:])

def moyenne_recursive(liste):
    if len(liste) == 0:
        return 0
    return somme_recursive(liste) / len(liste)

seuil = 10  # seuil moyenne faible

for groupe, notes in groupes.items():
    moy = moyenne_recursive(notes)
    if moy < seuil:
        alertes["groupe_faible"].append((groupe, round(moy, 2)))

# -------------------------------------------------
# 5️⃣ Étudiants avec écart important
# -------------------------------------------------

for nom, matieres in etudiants.items():
    toutes_notes = []

    for notes in matieres.values():
        toutes_notes.extend(notes)

    if len(toutes_notes) > 1:
        ecart = max(toutes_notes) - min(toutes_notes)
        if ecart > 10:
            alertes["ecart_important"].append((nom, ecart))

# -------------------------------------------------
# Affichage final
# -------------------------------------------------

print("\n============= ALERTES DETECTEES =============")

for type_alerte, valeurs in alertes.items():
    print(f"\n{type_alerte} :")
    if len(valeurs) == 0:
        print("  Aucune anomalie")
    else:
        for v in valeurs:
            print(" ", v)