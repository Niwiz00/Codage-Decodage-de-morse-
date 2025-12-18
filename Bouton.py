# Projet 5 écrit par MOISANT Lény TNSIB

# importe la classe Button du module tkinter
from tkinter import Button

class Bouton:
    # Le constructeur initialise un objet Bouton. Les paramètres permettent de modifier le bouton
    def __init__(self, fenetre, x, y, width, texte, fonction, visible = True):
        # stockent les valeurs passées en arguments
        self.fonction = fonction
        self.texte = texte
        # Création d’un bouton tkinter avec les propriétés
        self.button = Button(fenetre, text=texte, command=self.execute_commande,font=('bold',15),width=width,height=1, bg="lightgrey")
        self.x = x
        self.y = y
        self.visible = visible
        self._selectionne = False
        if visible:
            self.affiche()
    # exécute la fonction passée en paramètre lors de l'initialisation en lui donnant le texte du bouton
    # Cette méthode exécute la fonction associée au bouton, en passant le texte du bouton comme argument.
    def execute_commande(self):
        self.fonction(self.texte)

    # Ces méthodes modifient le fond du bouton pour signaler visuellement son état
    def selectionne(self):
        self.button.config(bg="green")
        self._selectionne = True
    def desselectionne(self):
        self.button.config(bg="white")
        self._selectionne = False

    # affiche() et cache() permettent de contrôler dynamiquement la visibilité du bouton.
    def affiche(self):
        # positionne le bouton à des coordonnées (x, y)
        self.button.place(x = self.x, y = self.y)
        self.visible = True

    def cache(self):
        # Masque le bouton en utilisant la méthode 'place_forget', qui le retire de l'interface graphique sans le détruire.
        self.button.place_forget()
        # Met à jour l'attribut `visible` pour indiquer que le bouton n'est plus visible.
        self.visible = False

    def bouge(self, x, y):
        # Met à jour les coordonnées 'x' et 'y' du bouton avec les nouvelles positions fournies en arguments.
        self.x = x
        self.y = y
        # Réaffiche le bouton à sa nouvelle position après avoir mis à jour ses coordonnées.
        self.affiche()

    # Cette méthode retourne un booléen indiquant si le bouton est visible.
    def est_visible(self):
        return self.visible

    # Cette méthode retourne un booléen indiquant si le bouton est sélectionné.
    def est_selectionne(self):
        return self._selectionne