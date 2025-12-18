# Projet 5 écrit par MOISANT Lény TNSIB

# Importation du module pygame pour gérer le son
import pygame

class Sons:
    def __init__(self):
        # Initialisation de pygame
        pygame.init()
        # Chargement du son pour un point
        self.son_point = pygame.mixer.Sound("sons/point.ogg")
        # Chargement du son pour un tiret
        self.son_tiret = pygame.mixer.Sound("sons/tiret.ogg")

    # Joue le son correspondant à un point en code Morse.
    def diffuse_point(self):
        self.son_point.play()

    # Joue le son correspondant à un tiret en code Morse.
    def diffuse_tiret(self):
        self.son_tiret.play()
