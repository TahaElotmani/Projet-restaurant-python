# Groupe 08 — Restaurant Order Management System

Petite application en Python pour gérer les commandes d'un restaurant :
ajouter, supprimer, rechercher, changer le statut, et voir quelques statistiques.

## Lancement

```
python main.py
```
(Python 3.10 minimum, à cause de `match-case`)

## Structure

- `data.py` : liste `orders`, lecture de `Restaurant.txt` et `save_orders`
- `Restaurant.txt` : données, une commande par ligne, informations séparées par des virgules
- `management.py` : `add_order`, `delete_order`, `update_order_status`
- `display.py` : `search_order`, `display_largest_order`, `display_orders`, `display_top_dish`
- `main.py` : menu et appel des fonctions
- `Rapport` : rapport LaTeX et PDF

Le fichier est lu au lancement et réécrit avec le choix 0. Lancer le programme depuis ce dossier, sinon `Restaurant.txt` n'est pas trouvé.
