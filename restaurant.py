from pile import *
from file import *
from datetime import datetime


class Restaurant:
    def __init__(self, name, cuisine_type):
        self.name = "SAMRANE RESTAURENT"
        self.cuisine_type = "Marocaine"
        self.adress="Abdelkhalak Torres,45000,Larache, Morocco"
        self.serveurs=["Mohamed","Youssef","Samir","Ahmed","Sami"]
        self.prix={"Pizza": 55, "Pasta": 80, "Salad": 35, "Burger": 72}
        self.pile_commandes = pile()
        self.file_commandes = file()
        self.commande_en_cours = []  # Liste des plats de la commande actuelle
        self.prix_commande_en_cours = 0  # Prix total de la commande en cours
        

    def affichier_separateurR(self, ch):
        print("="*20,"\033[91m" + ch + "\033[0m","="*20) 
    def affichier_separateurV(self, ch):
         print("="*20,"\033[92m" + ch + "\033[0m","="*20) 


    def describe_restaurant(self):
        print(f"{self.name} serves {self.cuisine_type} cuisine.")
        
    def imprimer_comandes(self,name,plat,quantité,Serveurs,prix):
        self.affichier_separateurV(self.name)
        print(f"\n Plat: {plat}\t\t Quantité: {quantité}\n Serveurs: {Serveurs} \n\t\tPrix: {prix}")
        self.affichier_separateurR(self.name)
       
        

    def ajouter_plat_a_commande(self, plat, quantité):
        """Ajouter un plat à la commande en cours de préparation"""
        if plat in self.prix:
            prix_plat = self.prix[plat] * quantité
            self.commande_en_cours.append((plat, quantité, prix_plat))
            self.prix_commande_en_cours += prix_plat
            return f"✓ {plat} x{quantité} ajouté à la commande ({prix_plat} DH)"
        else:
            return f"✗ Plat '{plat}' non trouvé!"
    
    def afficher_commande_en_cours(self):
        """Afficher les plats de la commande en cours"""
        if not self.commande_en_cours:
            print("\n--- Commande en cours (vide) ---")
            return
        
        print("\n--- Commande en cours ---")
        for i, (plat, quantité, prix) in enumerate(self.commande_en_cours, 1):
            print(f"{i}. {plat} x{quantité} = {prix} DH")
        print(f"Total: {self.prix_commande_en_cours} DH")
    
    def confirmer_commande(self):
        """Confirmer et enregistrer la commande en cours"""
        if not self.commande_en_cours:
            return "✗ Aucun plat dans la commande!"
        
        daba = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        commande_complete = {
            'plats': self.commande_en_cours.copy(),
            'prix_total': self.prix_commande_en_cours,
            'date': daba
        }
        enfiler(self.file_commandes, commande_complete)
        
        msg = f"\n✓ Commande confirmée!\n  Nombre de plats: {len(self.commande_en_cours)}\n  Prix total: {self.prix_commande_en_cours} DH\n  Date: {daba}\n"
        
        # Réinitialiser la commande en cours
        self.commande_en_cours = []
        self.prix_commande_en_cours = 0
        
        return msg
    
    def annuler_commande(self):
        """Annuler la commande en cours"""
        if not self.commande_en_cours:
            return "✗ Aucune commande en cours à annuler"
        
        self.commande_en_cours = []
        self.prix_commande_en_cours = 0
        return "✓ Commande annulée"
    
    def ajouter_commande(self, plat, quantité,prix):
        self.affichier_separateurV(self.name)
        if plat in self.prix:
            prix_total = self.prix[plat] * quantité
            commande = {'plats': [(plat, quantité, prix_total)], 'prix_total': prix_total, 'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
            enfiler(self.file_commandes, commande)
            msg = f"\n Commande ajoutée: {plat}, Quantité: {quantité}, Prix total: {prix_total} DH\n"
            self.affichier_separateurR(self.name)
            return msg
      
    def supprimer_commande(self):
        if not est_vide(self.file_commandes):
            commande = defiler(self.file_commandes)
            empiler(self.pile_commandes, commande)
            return f"Commande en cours de préparation: {commande}"
        else:
            return "Aucune commande à préparer."
        
    def afficher_commandes_en_cours(self):
        if not est_vide(self.pile_commandes):
            print("Commandes en cours de préparation:")
            for commande in self.pile_commandes:
                print(commande)
        else:
            print("Aucune commande en cours de préparation.")

