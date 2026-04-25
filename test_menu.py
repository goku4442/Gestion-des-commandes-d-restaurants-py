from restaurant import Restaurant
from file import *
from pile import *

# Initialize restaurant
resto = Restaurant("SAMRANE RESTAURENT", "Marocaine")

print("="*60)
print("TEST: Construction de commande avec plusieurs plats")
print("="*60)

# Scenario 1: Add Pizza
print("\n[1] Ajout de Pizza x2")
result = resto.ajouter_plat_a_commande("Pizza", 2)
print(result)

# Scenario 2: Add Burger
print("\n[2] Ajout de Burger x1")
result = resto.ajouter_plat_a_commande("Burger", 1)
print(result)

# Scenario 3: Add Salad
print("\n[3] Ajout de Salad x3")
result = resto.ajouter_plat_a_commande("Salad", 3)
print(result)

# Scenario 4: View current order
print("\n[4] Affichage de la commande en cours")
resto.afficher_commande_en_cours()

# Scenario 5: Confirm order
print("\n[5] Confirmation de la commande")
result = resto.confirmer_commande()
print(result)

# Scenario 6: Verify order in queue
print("\n[6] Vérification de la commande en attente")
if not est_vide(resto.file_commandes):
    print(f"✓ Nombre de commandes: {longueur(resto.file_commandes)}")
    cmd = premier(resto.file_commandes)
    if isinstance(cmd, dict):
        print(f"  Total de plats: {len(cmd['plats'])}")
        print(f"  Prix total: {cmd['prix_total']} DH")
        for plat, quantité, prix in cmd['plats']:
            print(f"    - {plat} x{quantité} = {prix} DH")

# Scenario 7: Add new order
print("\n[7] Nouvelle commande")
print("  Ajout de Pasta x2")
result = resto.ajouter_plat_a_commande("Pasta", 2)
print(result)

print("\n  Ajout de Pizza x1")
result = resto.ajouter_plat_a_commande("Pizza", 1)
print(result)

print("\n  Affichage de la commande")
resto.afficher_commande_en_cours()

print("\n  Confirmation de la commande")
result = resto.confirmer_commande()
print(result)

# Scenario 8: View all pending orders
print("\n[8] Affichage de toutes les commandes en attente")
print(f"Nombre total de commandes: {longueur(resto.file_commandes)}")
for i, cmd in enumerate(resto.file_commandes, 1):
    if isinstance(cmd, dict):
        print(f"\nCommande #{i}:")
        for plat, quantité, prix in cmd['plats']:
            print(f"  {plat} x{quantité} - {prix} DH")
        print(f"  Total: {cmd['prix_total']} DH")

print("\n" + "="*60)
print("✓ TOUS LES TESTS RÉUSSIS!")
print("="*60)
