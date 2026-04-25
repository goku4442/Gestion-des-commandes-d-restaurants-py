from pile import *
from file import *
from datetime import datetime
from restaurant import Restaurant


def menu_principale():
    """Menu principal du système de gestion des commandes du restaurant"""
    resto = Restaurant("SAMRANE RESTAURENT", "Marocaine")
    
    while True:
        print("\n" + "="*50)
        print("          MENU PRINCIPAL - SAMRANE RESTAURANT")
        print("="*50)
        print("1. Nouvelle commande multi-plats")
        print("2. Voir la commande en cours")
        print("3. Confirmer la commande")
        print("4. Annuler la commande")
        print("5. Voir les commandes en attente")
        print("6. Préparer la prochaine commande")
        print("7. Afficher les commandes en préparation")
        print("8. Infos du restaurant")
        print("9. Quitter")
        print("="*50)
        
        choix = input("Choisissez une option (1-9): ").strip()
        
        if choix == "1":
            print("\n--- Construire une Nouvelle Commande ---")
            while True:
                print(f"\nPlats disponibles: {list(resto.prix.keys())}")
                plat = input("Entrez le nom du plat (ou 'q' pour quitter): ").strip()
                
                if plat.lower() == 'q':
                    break
                
                try:
                    quantité = int(input("Entrez la quantité: ").strip())
                    result = resto.ajouter_plat_a_commande(plat, quantité)
                    print(result)
                    
                    continuer = input("Ajouter un autre plat? (o/n): ").strip().lower()
                    if continuer != 'o':
                        break
                except ValueError:
                    print("\033[91m✗ Quantité invalide!\033[0m")
        
        elif choix == "2":
            resto.afficher_commande_en_cours()
        
        elif choix == "3":
            result = resto.confirmer_commande()
            print(result)
        
        elif choix == "4":
            result = resto.annuler_commande()
            print(result)
        
        elif choix == "5":
            print("\n--- Commandes en Attente ---")
            if not est_vide(resto.file_commandes):
                print(f"Nombre de commandes: {longueur(resto.file_commandes)}")
                for i, cmd in enumerate(resto.file_commandes, 1):
                    if isinstance(cmd, dict):
                        print(f"\nCommande {i}:")
                        for plat, quantité, prix in cmd['plats']:
                            print(f"  {plat} x{quantité} = {prix} DH")
                        print(f"  Total: {cmd['prix_total']} DH")
                    else:
                        print(f"{i}. {cmd}")
            else:
                print("Aucune commande en attente.")
        
        elif choix == "6":
            print("\n--- Préparer une Commande ---")
            if not est_vide(resto.file_commandes):
                commande = defiler(resto.file_commandes)
                empiler(resto.pile_commandes, commande)
                if isinstance(commande, dict):
                    print(f"✓ Commande en cours de préparation:")
                    for plat, quantité, prix in commande['plats']:
                        print(f"  {plat} x{quantité}")
                else:
                    print(f"✓ Commande en cours de préparation: {commande}")
            else:
                print("✗ Aucune commande à préparer.")
        
        elif choix == "7":
            print("\n--- Commandes en Préparation ---")
            resto.afficher_commandes_en_cours()
        
        elif choix == "8":
            print("\n--- Informations du Restaurant ---")
            resto.describe_restaurant()
            print(f"Adresse: {resto.adress}")
            print(f"Serveurs: {', '.join(resto.serveurs)}")
            print(f"Tarifs:")
            for plat, prix in resto.prix.items():
                print(f"  {plat}: {prix} DH")
        
        elif choix == "9":
            print("\033[92m✓ Au revoir!\033[0m")
            break
        
        else:
            print("\033[91m✗ Option invalide! Essayez encore.\033[0m")


if __name__ == "__main__":
    menu_principale()
 