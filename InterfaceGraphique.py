# Projet 5 écrit par MOISANT Lény TNSIB

# importation du module tkinter
from tkinter import *

# class qui initialiser et gérer la fenêtre principale dans l'interface graphique.
class InterfaceGraphique:
    def __init__(self):
        # Initialise la fenêtre principale
        self._fenetre = Tk()
        # Définit le titre de la fenêtre.
        self._fenetre.title('Projet n°5     TNSIB_Lény_MOISANT')
        # Configure la taille de la fenêtre et sa couleur de fond.
        self._fenetre.config(width=1600, height=600, bg='lightgrey')
        self._non_bloquante_pause = None
        self._non_bloquante_fonction = None

    # Accesseur pour renvoyer la fenêtre
    def donne_fenetre(self):
        return self._fenetre
    # boucle principale

    # Fonction qui met à jour l'interface de manière non bloquante
    def actualisation(self):
        # Exécute la fonction définie
        self._non_bloquante_fonction()
        # Autorisé par mail par Mme. Boucher 25/01 - 26/01
        # Planifie le prochain appel après un délai défini
        self._fenetre.after(self._non_bloquante_pause, self.actualisation)

    # Boucle principale de l'interface graphique
    # Démarre la boucle principale de l'interface. non_bloquante_fonction: Fonction exécutée périodiquement.
    # pause: Temps (en millisecondes) entre chaque exécution.
    def mainloop(self, non_bloquante_fonction = None, pause = 1000):
        self._non_bloquante_pause = pause
        self._non_bloquante_fonction = non_bloquante_fonction
        # Si une fonction non bloquante est fournie, démarre l'actualisation périodique
        if non_bloquante_fonction != None:
            self.actualisation()
        # Lance la boucle principale de l'interface Tkinter
        self._fenetre.mainloop()

