# -*- coding: utf-8 -*-
"""
Created on Thu Sep 17 10:45:54 2020

@author: gwend
"""
from Compteur_class.py import Paquet_BJ
from tkinter import simpledialog

nb_paquet = simpledialog.askinteger("Saisie du jeu","Combien utilisez vous de paquets de cartes ?")

P=Paquet_BJ(nb_paquet)
