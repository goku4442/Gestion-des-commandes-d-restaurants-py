# 🍽️ Système de Gestion des Commandes - SAMRANE RESTAURANT

## Description
Un système complet de gestion des commandes pour un restaurant marocain. Cette application permet de gérer les commandes client, construire des commandes avec plusieurs plats, et suivre le processus de préparation.

## 🎯 Objectif
Ce projet démontre l'utilisation des structures de données fondamentales (pile et file) pour gérer efficacement le flux de commandes d'un restaurant.

---

## ✨ Fonctionnalités

### 1. **Gestion Multi-Plats**
   - Construire une commande avec plusieurs plats différents
   - Ajouter autant de plats que souhaité avant de confirmer
   - Voir le détail et le prix total de la commande en cours

### 2. **Gestion des Commandes**
   - Ajouter de nouveaux plats à une commande
   - Annuler une commande en cours
   - Confirmer une commande pour la placer en attente
   - Afficher toutes les commandes en attente
   - Préparer les commandes (passer de la file d'attente à la pile)

### 3. **Suivi de Préparation**
   - Utilise une **File (FIFO)** pour les commandes en attente
   - Utilise une **Pile (LIFO)** pour les commandes en préparation
   - Afficher l'état des commandes en cours de préparation

### 4. **Informations du Restaurant**
   - Afficher les plats disponibles et leurs tarifs
   - Liste des serveurs
   - Adresse et type de cuisine
   - Tous les tarifs en dinars marocain (DH)

---

## 📁 Structure du Projet

```
systeme_restaurant/
├── file.py                 # Implémentation de la structure File (Queue)
├── pile.py                 # Implémentation de la structure Pile (Stack)
├── restaurant.py           # Classe Restaurant avec la gestion des commandes
├── systeme.py             # Menu principal et interface utilisateur
├── test_menu.py           # Tests de la fonctionnalité multi-plats
└── README.md              # Ce fichier
```

---

## 🏗️ Architecture & Structures de Données

### **Pile (Stack) - `pile.py`**
- `pile()` - Crée une nouvelle pile
- `empiler(pile, element)` - Ajoute un élément au sommet
- `depiler(pile)` - Retire et retourne le dernier élément (LIFO)
- `sommet(pile)` - Affiche le dernier élément sans le retirer
- `est_vide(pile)` - Vérifie si la pile est vide
- `longueur(pile)` - Retourne le nombre d'éléments

**Utilisation** : Stockage des commandes en cours de préparation

### **File (Queue) - `file.py`**
- `file()` - Crée une nouvelle file
- `enfiler(file, element)` - Ajoute un élément à la fin
- `defiler(file)` - Retire et retourne le premier élément (FIFO)
- `premier(file)` - Affiche le premier élément sans le retirer
- `est_vide(file)` - Vérifie si la file est vide
- `longueur(file)` - Retourne le nombre d'éléments

**Utilisation** : Stockage des commandes en attente de préparation

### **Classe Restaurant - `restaurant.py`**

Méthodes principales:
- `ajouter_plat_a_commande(plat, quantité)` - Ajoute un plat à la commande actuelle
- `afficher_commande_en_cours()` - Affiche tous les plats de la commande active
- `confirmer_commande()` - Valide et enfile la commande dans la file
- `annuler_commande()` - Annule la commande en cours
- `supprimer_commande()` - Dépile une commande pour la préparer
- `afficher_commandes_en_cours()` - Affiche les commandes en préparation

---

## 🍽️ Menu du Restaurant

**Plats disponibles :**
| Plat | Prix (DH) |
|------|-----------|
| Pizza | 55 |
| Pasta | 80 |
| Salad | 35 |
| Burger | 72 |

**Serveurs :**
- Mohamed
- Youssef
- Samir
- Ahmed
- Sami

**Adresse :**
Abdelkhalak Torres, 45000, Larache, Morocco

---

## 🚀 Comment Utiliser

### Démarrer le programme
```bash
python systeme.py
```

### Workflow Recommandé

1. **Nouvelle Commande Multi-Plats (Option 1)**
   - Sélectionnez "1" pour commencer une nouvelle commande
   - Entrez le nom du plat (Pizza, Pasta, Salad, Burger)
   - Entrez la quantité désirée
   - Continuez à ajouter d'autres plats (répondez "o" à la question)
   - Quittez avec "q" quand terminé

2. **Voir la Commande (Option 2)**
   - Affiche tous les plats ajoutés avec le prix total

3. **Confirmer la Commande (Option 3)**
   - Valide et enfile la commande pour la préparation
   - Réinitialise pour une nouvelle commande

4. **Consulter les Commandes**
   - Option 5 : Voir les commandes en attente
   - Option 7 : Voir les commandes en préparation

5. **Gérer la Préparation (Option 6)**
   - Déplace la prochaine commande en attente vers la préparation

6. **Quitter (Option 9)**
   - Ferme l'application

---

## 📋 Exemple de Flux

```
Application Démarrée
│
├─ Créer nouvelle commande
│   ├─ Pizza x2 (110 DH) ✓
│   ├─ Burger x1 (72 DH) ✓
│   └─ Salad x3 (105 DH) ✓
│
├─ Total: 287 DH
│
├─ Confirmer commande
│   └─ Commande #1 → File d'attente
│
├─ Créer 2ème commande
│   ├─ Pasta x2 (160 DH) ✓
│   └─ Pizza x1 (55 DH) ✓
│
├─ Confirmer commande
│   └─ Commande #2 → File d'attente
│
├─ Préparer commande
│   └─ Commande #1 → Pile de préparation
│
└─ Afficher préparation
    └─ Commandes en cours...
```

---

## 💻 Technologies Utilisées

- **Python 3.x** - Langage de programmation
- **Collections (deque)** - Pour l'implémentation efficace de pile et file
- **Modules internes** - `datetime` pour les timestamps

---

## 🎓 Concepts Appliqués

1. **Programmation Orientée Objet** - Classe Restaurant
2. **Structures de Données** - Pile (Stack) et File (Queue)
3. **Manipulation de Collections** - Gestion des listes de commandes
4. **Interface Utilisateur en Console** - Menus interactifs
5. **Traitement d'Exceptions** - Gestion des entrées invalides
6. **Gestion d'État** - Suivi des commandes à différentes étapes

---

## 📝 Notes

- Les prix sont en dinars marocains (DH)
- Le système utilise des structures FIFO et LIFO pour une gestion réaliste
- Les couleurs (rouge/vert) dans le terminal améliorent la lisibilité
- Les commandes peuvent contenir plusieurs plats différents
- Chaque plat peut avoir une quantité indépendante

---

## ✅ Tests

Pour tester les fonctionnalités multi-plats :
```bash
python test_menu.py
```

Ce script teste :
- Création de commandes avec plusieurs plats
- Calcul automatique des prix
- Ajout et suppression de commandes
- Affichage et gestion du flux

---

## 👨‍💻 Auteur

**Projet : Système de Gestion de Restaurant**
- Démonstration des structures de données en Python
- Cas d'usage réel : gestion de commandes de restaurant
- Concept FIFO/LIFO appliqué au flux de travail

---

## 📞 Support

Pour des questions ou améliorations, veuillez consulter le code source :
- `restaurant.py` - Logique métier
- `systeme.py` - Interface utilisateur
- `pile.py` & `file.py` - Structures de base

---

**Bon appétit ! 🍽️✨**
