# Projet 5 écrit par MOISANT Lény TNSIB
from time import sleep

from InterfaceGraphique import *
from Sons import *
from Arbre import *
from Pile_File import *
from Bouton import *

# Initialisation de l'interface graphique
interface = InterfaceGraphique()
# Initialisation des sons pour jouer des signaux
sons = Sons()
# File utilisée pour gérer les actions en attente
actions_a_jouer = File()


# Dictionnaire représentant le code Morse : association entre lettres/symboles et leurs représentations Morse
code_morse = {"A": "°-", "B": "-°°°", "C": "-°-°", "D": "-°°", "E": "°",
         "F": "°°-°", "G": "--°", "H": "°°°°", "I": "°°", "J": "°---",
         "K": "-°-", "L": "°-°°", "M": "--", "N": "-°", "O": "---",
         "P": "°--°", "Q": "--°-", "R": "°-°", "S": "°°°", "T": "-",
         "U": "°°-", "V": "°°°-", "W": "°--","X": "-°°-", "Y": "-°--",
         "Z": "--°°", "1": "°----", "2": "°°---", "3": "°°°--", "4": "°°°°-",
         "5": "°°°°°", "6": "-°°°°", "7": "--°°°", "8": "---°°", "9": "----°",
         "0": "-----", ",": "--°°--", ".": "°-°-°-", "'": "°----°",
         "?": "°°--°°", "!": "-°-°--", ":": "---°°°"}

# Création d'un arbre binaire vide pour représenter le code Morse
arbre = Arbre()

# Fonction pour construire l'arbre binaire à partir du code Morse
# Chaque lettre ou symbole est inséré dans une branche spécifique en fonction des signaux '°' ou '-'
def construit_arbre(arbre, lettre, cmorse):
    # Récupère le premier symbole de la chaîne Morse
    symbole = cmorse[0]
    # Si la chaîne Morse n'est pas encore entièrement parcourue
    if len(cmorse) > 1:
        # Si le symbole est un point
        if symbole == '°':
            # Crée un nouveau nœud à gauche si inexistant
            if arbre.gauche == None:
                arbre.gauche = Arbre()
            # Appel récursif pour le reste de la chaîne
            construit_arbre(arbre.gauche, lettre, cmorse[1:])
        # Si le symbole est un tiret
        elif symbole == '-':
            # Crée un nouveau nœud à droite si inexistant
            if arbre.droite == None:
                arbre.droite = Arbre()
                # Appel récursif pour le reste de la chaîne
            construit_arbre(arbre.droite, lettre, cmorse[1:])
        else:
            # Erreur si le symbole n'est pas reconnu
            label_texte_erreur.config(text="Le symbole n'est pas reconnu")
            print ("erreur1")
    # Cas où la chaîne Morse ne contient qu'un seul symbole
    else:
        # Si le symbole est un point
        if symbole == '°':
            # Crée un nœud feuille pour la lettre
            if arbre.gauche == None:
                arbre.gauche = Arbre(lettre)
            else:
                # Met à jour la valeur si le nœud existe déjà
                arbre.gauche.valeur = lettre
        # Si le symbole est un tiret
        elif symbole == '-':
            # Crée un nœud feuille pour la lettre
            if arbre.droite == None:
                arbre.droite = Arbre(lettre)
            else:
                # Met à jour la valeur si le nœud existe déjà
                arbre.droite.valeur = lettre

# Remplissage de l'arbre binaire avec toutes les lettres et symboles du code Morse
for lettre in code_morse.keys():
    # Récupère le code Morse correspondant à la lettre
    code = code_morse[lettre]
    # Insère la lettre et son code Morse dans l'arbre
    construit_arbre(arbre, lettre, code)

# Fonction pour décoder un message en Morse en utilisant un arbre binaire
def Decodage(arbre, cmorse):
    # Vérifie si l'arbre est vide
    if arbre == None:
        return None

    # Récupère le premier symbole du code Morse
    symbole = cmorse[0]
    # Si le symbole est '°', on va à gauche dans l'arbre
    if symbole == '°':
        # Si d'autres symboles suivent, on continue la récursion
        if len(cmorse) > 1:
            return Decodage(arbre.gauche, cmorse[1:])
        # Si on est arrivé à une feuille, on retourne sa valeur
        if arbre.gauche != None:
            return arbre.gauche.valeur
        # Si pas de nœud gauche valide, retourne None
        return None
    # Si le symbole est '-', on va à droite dans l'arbre
    elif symbole == '-':
        # Même principe que pour la gauche
        if len(cmorse) > 1:
            return Decodage(arbre.droite, cmorse[1:])
        # Si on est arrivé à une feuille, on retourne sa valeur
        if arbre.droite != None:
            return arbre.droite.valeur
        # Si pas de nœud droite valide, retourne None
        return None
    else:
        # Erreur si le symbole n'est pas reconnu
        label_texte_erreur.config(text="Le symbole n'est pas reconnu")
        print("erreur2", symbole)

# Fonction pour encoder un caractère en Morse en parcourant l'arbre
def Codage(A, L, parcouru = "", selectionne = ""):
    # Si l'arbre est vide, retourne le code trouvé
    if A == None :
        return selectionne
    if A != None  :
        # Si on trouve la lettre recherchée, on stocke le chemin parcouru
        if A.valeur == L :
            selectionne = parcouru
        # Parcours récursif à gauche en ajoutant '°' au chemin
        Rep  = Codage(A.gauche, L, parcouru + '°', selectionne)
        # Si un résultat a été trouvé à gauche, on le retourne
        if Rep != "" :
            return Rep
        # Sinon, on continue le parcours récursif à droite en ajoutant '-'
        return Codage(A.droite, L, parcouru + '-', selectionne)


# Déclaration de deux files
F1 = File()
F2 = File()

# Fonction pour encoder un mot en Morse
def encode_mot():
    # Chaîne qui contiendra le code Morse final
    code = ""
    # Chaîne qui contiendra le mot en clair
    mot = ""

    # Tant que la file n'est pas vide
    while not F1.est_vide():
        # Récupère la lettre en tête de file
        lettre = F1.defile()
        # Ajoute la lettre au mot
        mot = mot + lettre

        # Si espace, ajoute un séparateur '/'
        if lettre == ' ':
            code = code + '/'
        else:
            # Encode la lettre en Morse
            cmorse = Codage(arbre, lettre)
            # Ajoute un espace si nécessaire
            if len(code) > 0 and code[len(code) - 1] != '/':
                code = code + ' '
            # Ajoute le code Morse au résultat
            code = code + cmorse

    # Met à jour l'affichage
    label_texte_code_morse.config(text=code)
    label_bip.config(text=mot + '\n' + code)
    label_texte_decode.config(text=mot)

# Décode un message en Morse contenu dans la file F2 et l'affiche.
def decode_morse():
    mot = ""
    code = ""
    # Parcourt la file contenant le code Morse
    while not F2.est_vide():
        # Défilement d'un élément de la file
        cmorse = F2.defile()
        # Ajout du code Morse avec un espace séparateur
        if len(code) > 0:
            code = code + " "
        code = code + cmorse

        # Détecte les séparateurs de mots en Morse
        if cmorse == '/':
            mot = mot + ' '
        else:
            # Décodage du code Morse en lettre
            lettre = Decodage(arbre, cmorse)
            # Vérifie si la lettre est reconnue
            if lettre == None:
                # Réinitialisation des labels d'affichage en cas d'erreur
                label_texte_code_morse.config(text="")
                label_bip.config(text="")
                label_texte_decode.config(text="")
                return False
            # Ajout de la lettre au mot décodé
            mot = mot + lettre

    # Mise à jour des affichages avec le texte décodé
    label_texte_code_morse.config(text=code)
    label_bip.config(text=mot + '\n' + code)
    label_texte_decode.config(text=mot)
    return True

# Détecte si l'entrée est en alphabet classique ou en Morse et lance l'encodage ou le décodage.
def detecte_type_code(_):
    # Réinitialisation des files et des affichages
    F1.vide_file()
    F2.vide_file()
    actions_a_jouer.vide_file()
    label_texte_code_morse.config(text="")
    label_bip.config(text="")
    label_texte_decode.config(text="")
    label_texte_erreur.config(text="")

    # Récupération du texte à traduire et transformation en majuscules
    texte_a_traduire = entree_texte_a_traduire.get().upper()
    taille_texte_a_traduire = len(texte_a_traduire)
    # Vérifie si l'entrée est vide
    if taille_texte_a_traduire == 0:
        return

    # Détection du type de texte (Morse ou alphabetique)
    est_code_morse = True
    est_alphabetique = True
    for caractere in texte_a_traduire:
        # Vérifie si tous les caractères appartiennent à l'alphabet
        if caractere not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890 ,.'?!:":
            est_alphabetique = False
        # Vérifie si tous les caractères appartiennent au Morse
        if caractere not in '°- /':
            est_code_morse = False

    if est_alphabetique:
        # Si le texte est alphabétique, il est ajouté à la file pour être encodé
        for caractere in texte_a_traduire:
            F1.enfile(caractere)
        # Vérification que tout le texte a bien été ajouté
        if F1.donne_nombre_elements() == taille_texte_a_traduire:
            encode_mot()
        else:
            label_texte_erreur.config(text="Erreur caractère non reconnu dans l'alphabet")
    elif est_code_morse:
        # Si le texte est en Morse, il est préparé pour être décodé
        cmorse = ""
        for caractere in texte_a_traduire:
            if caractere == ' ':
                if len(cmorse) > 0:
                    F2.enfile(cmorse)
                    cmorse = ""
            elif caractere == '/':
                if len(cmorse) > 0:
                    F2.enfile(cmorse)
                    cmorse = ""
                # Ajout du séparateur de mot
                F2.enfile('/')
            else:
                cmorse = cmorse + caractere
        # Ajoute le dernier élément restant dans cmorse s'il y en a un
        if len(cmorse) > 0:
            F2.enfile(cmorse)
        # Lancement du décodage du Morse
        if not decode_morse():
            label_texte_erreur.config(text="Code morse non reconnu")
    else:
        # L'entrée n'est ni Morse ni alphabétique
        label_texte_erreur.config(text="Entree non reconnue")

# Position de l'interface sur l'axe horizontal
position_interface_droite = 400

# Création du label et de la zone d'entrée pour le texte à traduire
label_titre_texte_a_traduire = Label(interface.donne_fenetre(), text="Texte à traduire (mot / phrase / code morse) :",font=('bold',15), bg="lightgrey")
label_titre_texte_a_traduire.place(x = position_interface_droite, y = 10)
entree_texte_a_traduire = Entry(font=('bold',15),width=37)
entree_texte_a_traduire.place(x = position_interface_droite, y = 40)
label_texte_erreur = Label (interface.donne_fenetre(), text="",font=('bold',15), bg="lightgrey",fg='red')
label_texte_erreur.place(x=900,y=40)

# Création des labels pour afficher le code Morse
label_titre_texte_code_morse = Label(interface.donne_fenetre(), text="Code Morse:",font=('bold',15), bg="lightgrey")
label_titre_texte_code_morse.place(x = position_interface_droite, y = 80)
label_texte_code_morse = Label(interface.donne_fenetre(), text="",font=('bold',15), bg="lightgrey")
label_texte_code_morse.place(x = position_interface_droite, y = 110)

# Création des labels pour afficher le texte décodé
label_titre_texte_decode = Label(interface.donne_fenetre(), text="Texte décodé:",font=('bold',15), bg="lightgrey")
label_titre_texte_decode.place(x = position_interface_droite, y = 150)
label_texte_decode = Label(interface.donne_fenetre(), text="",font=('bold',15), bg="lightgrey")
label_texte_decode.place(x = position_interface_droite, y = 180)


# Fonction pour afficher les caractères disponibles en Morse
def caracteres_disponibles(chaine):
    texte = ''
    for cle in chaine:
        texte = texte + cle + ' = ' + code_morse[cle] + '\n'
    return texte

# Création des labels affichant les caractères disponibles
label_caracteres_disponibles_titre = Label(text= 'Caractères disponibles :',font=('bold',13), bg="lightgrey",justify='left')
label_caracteres_disponibles_titre.place(x=60 , y= 10)
label_caracteres_disponibles_alphabetiques = Label(text= caracteres_disponibles('ABCEFGHIJKLMNOPQRSTUVWXYZ'),font=('bold',13), bg="lightgrey",justify='left')
label_caracteres_disponibles_alphabetiques.place(x=60 , y= 40)
label_caracteres_disponibles_numerics = Label(text= caracteres_disponibles('0123456789'),font=('bold',13), bg="lightgrey",justify='left')
label_caracteres_disponibles_numerics.place(x=180 , y= 40)
label_caracteres_disponibles_ponctuations = Label(text= caracteres_disponibles(".!?',:"),font=('bold',13), bg="lightgrey",justify='left')
label_caracteres_disponibles_ponctuations .place(x=180 , y= 290)
label_explication_espace = Label(text= 'espace = /',font=('arial',11), bg="lightgrey",justify='left')
label_explication_espace.place(x=180,y=405)

# Fonction pour écouter le code Morse et l'ajouter à la file d'actions
def ecoute(_):
    # Récupère le texte du label code morse
    code = label_texte_code_morse.cget("text")
    if len(code) == 0:
        return

    for caractere in code:
        if caractere == ' ':
            # Pause courte
            actions_a_jouer.enfile((None, 100, 0))
        elif caractere == '/':
            # Pause longue (espace entre mots)
            actions_a_jouer.enfile((None, 300, 0))
        elif caractere == '°':
            # Signal court
            actions_a_jouer.enfile((caractere, 38, 10))
        elif caractere == '-':
            # Signal long
            actions_a_jouer.enfile((caractere, 38, 30))

# Fonction qui annule l'écoute en vidant la file des actions à jouer
def annule_ecoute(_):
    actions_a_jouer.vide_file()

# Création des boutons pour écouter et stopper l'écoute du code Morse
bouton_ecoute = Bouton(interface.donne_fenetre(), position_interface_droite, 240, 17, "Ecouter code", ecoute)
bouton_annule_ecoute = Bouton(interface.donne_fenetre(), position_interface_droite + 200, 240, 17, "Stopper ecoute", annule_ecoute)

# Création du label pour afficher les signaux sonores et visuels du Morse
label_bip = Label(interface.donne_fenetre(), text="BIP", bg="white", fg="black", font=('bold',30),width=50,height=5)
label_bip.place(x = position_interface_droite, y = 300)

# Variables de contrôle pour la gestion du clignotement et des pauses
# Nombre d'illuminations du label
nb_illumination = 0
# Nombre de pauses entre les signaux
nb_pause = 0
# Stocke la dernière entrée pour détecter les changements
entree_precedente = None

# Fonction principale qui gère l'animation et la lecture des signaux
def fonction():
    global nb_pause, nb_illumination, entree_precedente

    # Récupération de l'entrée utilisateur
    entree = entree_texte_a_traduire.get()
    # Si l'entrée a changé, on détecte son type (Morse ou alphabet)
    if entree_precedente  != entree:
        detecte_type_code(None)
        entree_precedente = entree

    # Gestion des pauses et des actions à jouer
    if nb_pause == 0:
        if not actions_a_jouer.est_vide():
            caractere, pause, illumination = actions_a_jouer.defile()
            # Pause uniquement
            if caractere == None:
                nb_pause = pause
            # Point en Morse
            elif caractere == '°':
                sons.diffuse_point()
                nb_illumination = illumination
                nb_pause = pause
            # Tiret en Morse
            elif caractere == '-':
                nb_illumination = illumination
                sons.diffuse_tiret()
                nb_pause = pause
    else:
        # Décrémente la pause restante
        nb_pause = nb_pause - 1

    # Gestion de l'illumination du label pour le signal visuel
    if nb_illumination != 0:
        # Activation du clignotement
        label_bip.config(bg="black", fg="white")
        nb_illumination = nb_illumination - 1
    else:
        # Retour à l'état initial
        label_bip.config(bg="white", fg="black")


# Lancement de la boucle principale de l'interface non bloquante
# Autorisé par mail par Mme. Boucher 25/01 - 26/01
interface.mainloop(fonction, 10)

