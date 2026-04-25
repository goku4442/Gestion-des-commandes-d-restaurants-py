from collections import deque

def file():
        return deque()

def enfiler(file, element):
        file.append(element)

def defiler(file):
        return file.popleft()

def premier(file):
        return file[0]

def est_vide(file):
        return len(file) == 0

def longueur(file):
        return len(file)