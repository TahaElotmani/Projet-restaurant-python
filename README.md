# 🍽️ Système de gestion de restaurant

Une application simple en ligne de commande, écrite en Python, pour gérer les commandes d'un restaurant. Les données sont enregistrées dans un fichier texte.

## Fonctionnalités

- Ajouter une commande (numéro unique, quantité positive)
- Supprimer une commande par son numéro
- Rechercher une commande par son numéro
- Afficher la commande au montant le plus élevé
- Afficher toutes les commandes
- Modifier le statut d'une commande
- Afficher le plat le plus demandé (les ex æquo sont tous affichés)
- Charger les commandes au démarrage et les enregistrer à la fermeture

## Structure du projet

| Fichier | Rôle |
|---------|------|
| `main.py` | Menu et saisie de l'utilisateur |
| `management.py` | Ajout, suppression et modification des commandes |
| `display.py` | Recherche, affichage et statistiques |
| `data.py` | Chargement et sauvegarde des commandes |
| `Restaurant.txt` | Commandes enregistrées |

## Prérequis

- Python 3.10 ou plus récent (le programme utilise `match` / `case`)
- Aucune bibliothèque externe

## Lancement

Téléchargez le projet, ouvrez un terminal dans son dossier, puis exécutez :

```bash
python main.py
```

## Menu

Le menu du programme est affiché en anglais :

```
===== RESTAURANT MANAGEMENT SYSTEM =====
1. Add order
2. Delete order
3. Search order
4. Display largest order
5. Display all orders
6. Update order status
7. Display top dish
0. Exit
```

## Format des données

Chaque ligne de `Restaurant.txt` représente une commande :

```
numéro,nom_du_client,plat,quantité,prix_unitaire,statut
1,Adam,Pizza,2,50.0,en preparation
```

Lors de la modification d'un statut, les valeurs acceptées sont `en préparation`, `prête` et `servie`.

## Limites

- Les modifications sont enregistrées uniquement en quittant avec l'option `0`.
- Les noms des clients et des plats ne doivent pas contenir de virgules.
- Saisir du texte à la place d'un nombre arrête le programme avec une erreur.
- Le statut est vérifié lors de la modification d'une commande, mais pas lors de son ajout.
