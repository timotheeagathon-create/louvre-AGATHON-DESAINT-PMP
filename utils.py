import json
import os


#1 fait
def chemin(nom):
    return os.path.join("data", nom)
chemin("visiteurs.json")

#2 fait
def charger_fichier(nom):
    with open(chemin(nom), "r", encoding="utf-8") as f:
        return json.load(f)

print(charger_fichier("visiteurs.json"))


#3 fait
def ecrire_json(donnees, nom):
    os.makedirs("data", exist_ok=True)
    with open(chemin(nom), "w", encoding="utf-8") as f:
        json.dump(donnees, f, ensure_ascii=False, indent=4)

#4 fait
def noter_au_journal(message):
    os.makedirs("data", exist_ok=True)
    with open(chemin("journal_enquete.txt"), "a", encoding="utf-8") as f:
        f.write(message + "\n")

#5 fait
def remplacer_rapport(contenu):
    os.makedirs("data", exist_ok=True)
    with open(chemin("rapport_final.txt"), "w", encoding="utf-8") as f:
        f.write(contenu)

#6 fait
def trier(scores):
    liste = list(scores.items())
    for i in range(len(liste)):
        for j in range(i + 1, len(liste)):
            if liste[j][1] > liste[i][1]:
                liste[i], liste[j] = liste[j], liste[i]
    return liste