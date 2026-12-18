# ______________________________________________________________________________
#
# Exercice 7 : Utilisation des communications collectives MPI_REDUCE
#
#
# Dans cet exercice, nous intégrons la fonction f(x) = sin(x) de
# manière numérique entre 0 et pi/2 et de manière parallèle
# On utilise une intégration par la méthode des rectangles.
# Le domaine est subdivisé suivant le nombre de processus MPI demandé.
#
#
#          delta
# 0         <>                                          pi/2
# |                 |                 |                 |
# |--|--|--|--|--|--|--|--|--|--|--|--|--|--|--|--|--|--|
# |                 |                 |                 |
#  Premier domaine    deuxième domaine  troisième domaine
#  MPI
#  <--------------->
#    rank_length
#  |                |
# min              max
#
# ______________________________________________________________________________

import numpy as np
import time

# __________________________________
# Paramètres globaux

# Discrétisation par processus
nb_cells = 10000000

# __________________________________
# Paramètres locaux

min   = 0                            # Minimum local du rang
max   = 0.5*np.pi                        # Maximum local du rang
delta = (max-min) / nb_cells

time.sleep(0.5)

# __________________________________
# Intégration

integration = 0

for i in range(nb_cells):
    x = min + 0.5 * delta + i * delta
    integration += delta * np.sin(x)


print()
print(" Integration : {}".format(integration))

