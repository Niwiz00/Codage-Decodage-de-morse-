# Projet 5 écrit par MOISANT Lény TNSIB

class Arbre :
    # Constructeur de la classe Arbre.
    def __init__(self,v=None):
        # Attributs
        self.valeur = v
        self.gauche = None
        self.droite = None
    def __str__(self, niv = 0):
        # Cette condition ne sera jamais vraie car "self" est toujours une instance valide
        if self == None:
            return ''
        else :
            # Création de la représentation du nœud courant avec indentation
            noeud = ' ' * 4 * niv + str(self.valeur)+ "<"+"\n"
            # Augmente le niveau d'indentation pour les sous-arbres
            niv = niv + 1
            # Construction de la représentation de l'arbre (droite, noeud, gauche)
            t = Arbre.__str__(self.droite,niv)+ noeud + Arbre.__str__(self.gauche,niv)
            return t
