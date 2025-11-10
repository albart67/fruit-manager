import json

def ouvrir_prix(path = "data/prix.json"):   
    with open(path, 'r', encoding = 'utf-8') as fichier:
        prix = json.load(fichier)
    return prix

def ouvrir_inventaire(path = "data/inventaire.json"):
    with open(path, 'r', encoding = 'utf-8') as fichier:
        inventaire = json.load(fichier)
    return inventaire

def ecriture_inventaire(inventaire, path="data/inventaire.json"):
    with open(path, 'w', encoding='utf-8') as fichier:
        json.dump(inventaire, fichier,ensure_ascii=False, indent=4)

def ouvrir_tresorerie(path="data/tresorerie.txt"):
    with open(path, 'r', encoding='utf-8') as fichier:
        tresorerie = float(fichier.read().strip())
    return tresorerie

def ecriture_tresorerie(tresorerie, path="data/tresorerie.txt"):
    with open(path, 'w', encoding='utf-8') as fichier:
        fichier.write(str(tresorerie))


# def ouvrir_tresorerie(path="data/tresorerie.txt"):
#     with open(path, 'r', encoding='utf-8') as fichier:
#         tresorerie = json.load(fichier)
#     return tresorerie

# def ecriture_tresorerie(tresorerie, path="data/tresorerie.txt"):
#     with open(path, 'w', encoding='utf-8') as fichier:
#         json.dump(tresorerie, fichier, ensure_ascii=False, indent=4)

def afficher_tresorerie(tresorerie):
    print(f"\n Trésorerie actuelle : {tresorerie:.2f} euros")

def afficher_inventaire(inventaire):
    print("Inventaire des fruits :")
    for fruit, quantite in inventaire.items():
        print(f" - {fruit.capitalize()} : {quantite} unités")

def recolter(inventaire, fruit, quantite):
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite
    print(f"\n Recolte {quantite} {fruit} supplémentaires")  

def vendre(inventaire, fruit, quantite, tresorerie, prix):
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        tresorerie += quantite * prix.get(fruit, 0)  # Supposons que chaque fruit se vend à 1 euros
        print(f"\n Vente de {quantite} {fruit} !")
        return (inventaire, tresorerie)
    else:
        print(f"\n Stock insuffisant pour vendre {quantite} {fruit} unites")

if __name__ == "__main__":
    inventaire = ouvrir_inventaire()
    tresorerie = ouvrir_tresorerie()
    afficher_tresorerie(tresorerie)
    afficher_inventaire(inventaire)
    prix = ouvrir_prix()    

    recolter(inventaire, "bananes", 20)
    inventaire, tresorerie = vendre(inventaire, "bananes", 2, tresorerie, prix) 

    ecriture_inventaire(inventaire)
    ecriture_tresorerie(tresorerie)

