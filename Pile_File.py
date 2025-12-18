# Projet 5 écrit par MOISANT Lény TNSIB

class Pile:
    # Le constructeur __init__ initialise un attribut
    def __init__(self):
        self.valeurs = []
    # La méthode est_vide retourne True si la pile est vide (c’est-à-dire si la liste valeurs ne contient aucun élément), et False sinon.
    def est_vide(self):
        return self.valeurs == []
    # La méthode empile ajoute un nouvel élément valeur en haut de la pile en utilisant append sur la liste valeurs.
    def empile(self, valeur):
        self.valeurs.append(valeur)
    # La méthode depile supprime et retourne l’élément situé en haut de la pile en utilisant pop si la pile n'est pas vide.
    # Elle retourne None si la pile est vide
    def depile(self):
        if self.valeurs:
            return self.valeurs.pop()
    # La méthode __str__ permet d'afficher la pile en chaine de caractères
    def __str__(self):
        # Boucle sur chaque élément de valeurs, en construisant une chaîne "ch" qui représente chaque élément : | valeur |
        # pour montrer chaque niveau de la pile. Les éléments sont ajoutés de sorte que l’élément le plus haut apparaisse
        # en haut, avec une ligne de base ⎺⎺⎺⎺⎺ pour indiquer le bas de la pile.
        ch = ''
        for x in self.valeurs:
            ch = "| " + str(x) + " |" + "\n" + ch
        return ch + " ⎺⎺⎺⎺⎺\n"
    # La méthode vide_file permet de vider la pile de ses éléments
    def vide_pile(self):
        self.valeurs = []
    # La méthode donne_nombre_elements retourne le nombre d'éléments que contient la pile
    def donne_nombre_elements(self):
        return len(self.valeurs)

class File:
    # Le constructeur __init__ initialise un attribut
    def __init__(self):
        self.valeurs = []
    # La méthode enfile, ajoute un nouvel élément valeur à la fin de la file en utilisant append sur la liste valeurs.
    def enfile(self, valeur):
        self.valeurs.append(valeur)
    # La méthode defile supprime et retourne l’élément situé en début de la file en utilisant pop si la file n'est pas vide.
    # Elle retourne None si la file est vide
    def defile(self):
        if self.valeurs:
            return self.valeurs.pop(0)
    # La méthode est_vide retourne True si la file est vide (c’est-à-dire si la liste valeurs ne contient aucun élément), et False sinon.
    def est_vide(self):
        return self.valeurs == []
    # La méthode __str__ permet d'afficher la pile en chaine de caractères
    def __str__(self):
        # Boucle sur chaque élément de valeurs, en construisant une chaîne "ch" qui représente chaque élément : <- valeur
        # pour montrer chaque élément de la file. Les éléments sont ajoutés de sorte que l’élément apparaisse à la fin
        ch = ""
        for x in self.valeurs:
            ch = ch + " <- " + str(x)
        return ch
    # La méthode vide_file permet de vider la file de ses éléments
    def vide_file(self):
        self.valeurs = []
    # La méthode donne_nombre_elements retourne le nombre d'éléments que contient la file
    def donne_nombre_elements(self):
        return len(self.valeurs)