inventaire = {
    "bananes":120,
    "mangues": 85,
    "ananas": 55,
    "noix de coco":60,
    "papayes":30
}


def ouvrir_inventaire(path = "inventaire.json"):
    with open(inventaire.json, 'r', encoding = 'utf-8') as fichier:
        inventaire = json.load(fichier)
    return inventaire

def ecriture_inventaire(inventaire, path="inventaire.json"):
    with open(path, 'w', encoding='utf-8') as fichier:
        json.dump(inventaire, fichier,ensure_ascii=False, indent=4)

def afficher_inventaire(inventaire):
    print("Inventaire des fruits :")
    for fruit, quantite in inventaire.items():
        print(f" - {fruit.capitalize()} : {quantite} unités")

def recolter(inventaire, fruit, quantite):
    inventaire[fruit] = inventaire.get(fruit, 0) + quantite
    print(f"\n Recolte {quantite} {fruit} supplémentaires")  

def vendre(inventaire, fruit, quantite):
    if inventaire.get(fruit, 0) >= quantite:
        inventaire[fruit] -= quantite
        print(f"\n Vente de {quantite} {fruit} !")
    else:
        print(f"\n Stock insuffisant pour vendre {quantite} {fruit} unites")

if __name__ == "__main__":
    afficher_inventaire(inventaire)
    recolter(inventaire, "bananes", 20)
    vendre(inventaire, "mangues", 10)
    afficher_inventaire(inventaire)