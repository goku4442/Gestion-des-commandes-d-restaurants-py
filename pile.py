from collections import deque


def pile():
        return deque()

def empiler(pile, element):
        pile.append(element)

def depiler(pile):
        return pile.pop()

def sommet(pile):
        return pile[-1]

def est_vide(pile):
        return len(pile) == 0

def longueur(pile):
        return len(pile)