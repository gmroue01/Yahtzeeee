c'est quoi en dés en python ?

Un dé = integer aléatoire entre 1 et 6.

Implémentation : 

```python 
dice_roll = random.randrange(1,7)
```
la fonction randrange défint le stop comme non compris.


c'est quoi lancé 5 dès en python ?

c'est générer une liste de 5 éléments avec 5 integers aléatoire entre 1 et 6.


Comment compter l'occurence d'un élément dans une list ?

```python
a = [e,e,e,e,e,e]
c = a.count(e)
print(c) # 6
```

Qu'est-ce qu'une grille de figure représente en python ?

Un dict ? oui

Dans le jeu c'est la grille de la figure qui indique si la figure est prise ou pas. 

Comment barrer une figure ?

Pour barrer une figure, il faut en fait vérifier la condition suivante : l'utilisateur n'a pas plus de figure disponible.

Il faut alors rechanger la logic de is_valid_figure qui doit indiquer toutes les figures possibles. Si aucune n'est possible il doit barrer. Cela implique d'avoir en paramètre la grille de yahtzee.


