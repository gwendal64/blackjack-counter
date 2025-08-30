# -*- coding: utf-8 -*-
"""
Created on Sat Mar 21 23:44:07 2020

@author: Gwendal
"""
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg 
from matplotlib.figure import Figure
import tkinter as tk
from tkinter import simpledialog

class Paquet_BJ :
    
    listCartes = ["As", "2", "3", "4", "5", "6", "7", "8", "9", "10"]
    listCategories = ["Petite", "Neutre", "Grosse"]
    
    def __init__(self, nb_paquet=8):
        self.nbPaquet = nb_paquet   #Nombre de paquets utilisés dans le jeu
        self.nbCarte = [4*nb_paquet for i in range(9)]+[16*nb_paquet]#nombre de carte par type de carte
        self.nbCategories = [sum(self.nbCarte[1:6]), sum(self.nbCarte[6:9]),
                             self.nbCarte[0]+self.nbCarte[9]] #nombre de carte par catégorie
        self.compte = 0
        self.Calcul_probas()
        print(self.probas)


    def decompter(self, carte): #décompter la carte choisie. Carte : entier entre 0 et 9
        self.nbCarte[carte]-=1 
        self.nbCategories = [sum(self.nbCarte[1:6]), sum(self.nbCarte[6:9]),
                             self.nbCarte[0]+self.nbCarte[9]] #màj du nombre de cartes par catégories

    def comptage(self):
        comptePos = 20*self.nbPaquet - self.nbCategories[0] #nbre total de petites cartes au départ - nbre de petites cartes actuel
        compteNeg = 20*self.nbPaquet - self.nbCategories[2] # idem pour les grandes cartes
        self.compte = comptePos - compteNeg
            
    def Calcul_probas(self):
        self.probas = []
        for i in range(12,21):
            count = 0
            for j in range(21-i+1,11):#compte le nombre de cartes dont la valeur est > i
                count += self.nbCarte[j-1]
            self.probas.append(int(count/sum(self.nbCarte)*100))
        




class App_BJ (tk.Tk):
    COLOR_BG = "#2C354E"
    COLOR_TEXT = "#FFFFFF"
    COLOR_BAR = "#85D2F5"
    
    def __init__(self, *args, **kwargs):
        
        tk.Tk.__init__(self, *args, **kwargs)
        self["bg"] = App_BJ.COLOR_BG
        self.title("Compteur de cartes 21")
        
        self.nbPaquet = simpledialog.askinteger("Saisie du jeu","Combien utilisez vous de paquets de cartes ?", parent=self)
        self.paquet = Paquet_BJ(self.nbPaquet)
        
        self.wm_attributes("-topmost", 1)

        self.frame = tk.Frame(self)
        self.frame.pack(side="top", fill="both", expand = True)
        
        self.create_widget()
        
    def create_widget(self):
        self.create_fenetre_graphiques()
        self.create_boutons_cartes()
        
            
    def create_boutons_cartes(self):
        for i in range(10):
            tk.Button(self, text = Paquet_BJ.listCartes[i], width = 10, height = 4,
                      command=lambda i=i : self.actualiser(i),
                      bg='#3C97E1', fg='white').pack(side='left')
            self.bind(f'{i}', lambda event, i=i: self.actualiser(i-1))


    def create_fenetre_graphiques(self):
        self.fenetre_graphiques = tk.Toplevel(self)
        self.fenetre_graphiques.geometry("480x720")
        self.fenetre_graphiques.wm_attributes("-topmost", 2)
            
        self.create_graphs()
            
        
    def actualiser(self, carte):#carte : entier entre 0 et 9
        self.paquet.decompter(carte)
        self.paquet.comptage()
        self.paquet.Calcul_probas()
        
        self.ax1.clear()
        self.ax2.clear()
        self.ax3.clear()
        
        rects1 = self.ax1.bar(Paquet_BJ.listCartes, self.paquet.nbCarte)
        rects2 = self.ax2.bar(Paquet_BJ.listCategories, self.paquet.nbCategories)
        rects3 = self.ax3.bar([i for i in range(12,21)],self.paquet.probas)
        
        for (ax, rects) in zip([self.ax1,self.ax2,self.ax3], [rects1, rects2, rects3]):
            ax.set_yticks([])
            y_max = max([rect.get_height() for rect in rects])
            ax.set_ylim(ymax = y_max*1.2)
            
        self.ax1.set_title(f"{self.paquet.compte}", color = App_BJ.COLOR_TEXT)
        self.ax3.set_ylabel("Risque de\n dépasser 21", color = App_BJ.COLOR_TEXT)
        self.ax3.set_xticks(range(12, 21, 1))
        
        self.autolabel(self.ax1,rects1)
        self.autolabel(self.ax2, rects2)
        self.autolabel(self.ax3, rects3, "%")
        
        self.fig.canvas.draw()
        
    def create_graphs(self):
        self.fig = Figure(figsize=(8, 6), dpi=112, facecolor=App_BJ.COLOR_BG)
        self.ax1 = self.fig.add_subplot(311, facecolor=App_BJ.COLOR_BG)
        self.ax2 = self.fig.add_subplot(312, facecolor=App_BJ.COLOR_BG)
        self.ax3 = self.fig.add_subplot(313, facecolor=App_BJ.COLOR_BG)
        
        rects1 = self.ax1.bar(Paquet_BJ.listCartes, self.paquet.nbCarte)
        rects2 = self.ax2.bar(Paquet_BJ.listCategories, self.paquet.nbCategories)
        rects3 = self.ax3.bar([i for i in range(12,21)],self.paquet.probas)
        
        for (ax, rects) in zip([self.ax1,self.ax2,self.ax3], [rects1, rects2, rects3]):
            ax.spines['top'].set_visible(False)
            ax.spines['bottom'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.spines['left'].set_visible(False)
            
            ax.set_yticks([])
            y_max = max([rect.get_height() for rect in rects])
            ax.set_ylim(ymax = y_max*1.2)
            
        self.ax1.set_title(f"{self.paquet.compte}", color = App_BJ.COLOR_TEXT, fontsize=20)
        self.ax3.set_ylabel("Risque de\n dépasser 21", color = App_BJ.COLOR_TEXT)
        self.ax3.set_xticks(range(12, 21, 1))
        
        self.autolabel(self.ax1,rects1)
        self.autolabel(self.ax2, rects2)
        self.autolabel(self.ax3, rects3,"%")
        
        self.graph = FigureCanvasTkAgg(self.fig, master=self.fenetre_graphiques) 
        self.canvas = self.graph.get_tk_widget() 
        self.canvas.pack(expand = "yes", fill = "both")       
    
    def autolabel(self, ax, rects, string = ""):
        """Attach a text label above each bar in *rects*, displaying its height."""
        for rect in rects:
            height = rect.get_height()
            ax.annotate('{}{}'.format(height,string),
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom',color = App_BJ.COLOR_TEXT)
  

          
if __name__ == "__main__":
    app = App_BJ()
    app.mainloop()