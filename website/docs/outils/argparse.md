# Arguments en ligne de commande avec argparse

Pour étudier un code de calcul, on le lance souvent de nombreuses fois
avec des paramètres différents : taille du maillage, nombre
d'itérations, schéma numérique… Modifier le code source à chaque fois
est lent et source d'erreurs. Il est bien plus pratique de passer ces
paramètres **au lancement**, dans la ligne de commande :

```bash
python simulation.py --Nx 512 --iterations 50
```

Le module [`argparse`](https://docs.python.org/fr/3/library/argparse.html)
de la bibliothèque standard de Python permet de lire ces arguments
simplement. Il n'y a rien à installer.

## Sans argparse : `sys.argv`

Python place les mots de la ligne de commande dans la liste `sys.argv`.
Le premier élément est le nom du script, les suivants sont les
arguments, **sous forme de chaînes de caractères** :

```python
import sys

print(sys.argv)
```

```console
$ python script.py 512 50
['script.py', '512', '50']
```

On peut s'en contenter pour un seul argument, mais il faut tout gérer à
la main : convertir les chaînes en nombres, prévoir des valeurs par
défaut, vérifier qu'il y a assez d'arguments, se souvenir de l'ordre…
C'est exactement ce que fait `argparse` à notre place.

## Un premier exemple

```python title="simulation.py"
import argparse

# 1. On crée l'analyseur, avec une description du programme
parser = argparse.ArgumentParser(description="Simulation de diffusion de la chaleur")

# 2. On déclare les arguments attendus
parser.add_argument("--Nx", type=int, default=128, help="nombre de points en x")
parser.add_argument("--Ny", type=int, default=64, help="nombre de points en y")
parser.add_argument("--iterations", type=int, default=1000, help="nombre d'itérations")

# 3. On lit la ligne de commande
args = parser.parse_args()

# 4. Les valeurs sont des attributs de `args`, déjà converties
print(f"Nx = {args.Nx}, Ny = {args.Ny}, iterations = {args.iterations}")
```

Chaque argument se déclare avec `add_argument` :

`type`
:   Le type de la valeur. `argparse` convertit la chaîne lue (`int`,
    `float`, `str`…). Sans `type`, la valeur reste une chaîne.

`default`
:   La valeur utilisée si l'argument n'est pas donné.

`help`
:   Une courte description, affichée dans l'aide du programme.

On peut alors donner tout ou partie des arguments, dans n'importe quel
ordre :

```console
$ python simulation.py
Nx = 128, Ny = 64, iterations = 1000

$ python simulation.py --Nx 512 --iterations 50
Nx = 512, Ny = 64, iterations = 50

$ python simulation.py --Nx=512
Nx = 512, Ny = 64, iterations = 1000
```

### L'aide est générée automatiquement

L'option `-h` (ou `--help`) affiche l'aide construite à partir des
déclarations, sans écrire une ligne de plus :

```console
$ python simulation.py -h
usage: simulation.py [-h] [--Nx NX] [--Ny NY] [--iterations ITERATIONS]

Simulation de diffusion de la chaleur

options:
  -h, --help            show this help message and exit
  --Nx NX               nombre de points en x
  --Ny NY               nombre de points en y
  --iterations ITERATIONS
                        nombre d'itérations
```

C'est le premier réflexe à avoir face à un script inconnu : le lancer
avec `-h` pour connaître ses paramètres.

### Les erreurs sont détectées

Si un argument est mal écrit ou a le mauvais type, le programme
s'arrête tout de suite avec un message clair, au lieu de planter plus
loin ou de calculer avec une mauvaise valeur :

```console
$ python simulation.py --Nx abc
usage: simulation.py [-h] [--Nx NX] [--Ny NY] [--iterations ITERATIONS]
simulation.py: error: argument --Nx: invalid int value: 'abc'

$ python simulation.py --nx 12
usage: simulation.py [-h] [--Nx NX] [--Ny NY] [--iterations ITERATIONS]
simulation.py: error: unrecognized arguments: --nx 12
```

Attention, les noms sont sensibles à la casse : `--nx` n'est pas
`--Nx`.

## Les options les plus utiles

L'exemple suivant regroupe les cas que vous rencontrerez le plus
souvent :

```python title="options.py"
import argparse

parser = argparse.ArgumentParser(description="Démonstration des options")

# Argument positionnel : sans tiret, obligatoire
parser.add_argument("fichier", help="fichier de résultats à lire")

# Nom court et nom long
parser.add_argument("-N", "--points", type=int, default=100, help="nombre de points")

# Plusieurs valeurs pour un même argument
parser.add_argument("--taille", type=float, nargs=3, default=[1.0, 1.0, 1.0],
                    help="taille du domaine en x, y et z")

# Liste de valeurs autorisées
parser.add_argument("--schema", choices=["euler", "rk2", "rk4"], default="rk2",
                    help="schéma d'intégration en temps")

# Interrupteur : vaut True si l'option est présente, False sinon
parser.add_argument("--verbose", action="store_true", help="affiche plus d'informations")

args = parser.parse_args()
print(args)
```

```console
$ python options.py resultats.h5
Namespace(fichier='resultats.h5', points=100, taille=[1.0, 1.0, 1.0], schema='rk2', verbose=False)

$ python options.py resultats.h5 -N 50 --taille 2 1 0.5 --schema rk4 --verbose
Namespace(fichier='resultats.h5', points=50, taille=[2.0, 1.0, 0.5], schema='rk4', verbose=True)
```

| Déclaration | Effet |
|---|---|
| `"fichier"` (sans tiret) | argument **positionnel** : obligatoire, repéré par sa position |
| `"-N", "--points"` | deux noms pour la même option ; la valeur est dans `args.points` |
| `nargs=3` | l'option attend 3 valeurs, récupérées dans une liste |
| `choices=[...]` | seules ces valeurs sont acceptées, les autres provoquent une erreur |
| `action="store_true"` | option sans valeur, qui active un comportement |
| `required=True` | rend obligatoire une option avec tiret |

Le nom de l'attribut vient du nom long, sans les tirets : `--points`
donne `args.points`. Un tiret au milieu du nom devient un tiret bas :
`--pas-de-temps` donne `args.pas_de_temps`.

## Avec MPI

Avec `mpirun`, **tous les rangs reçoivent la même ligne de commande**.
Chaque rang appelle `parse_args` et obtient les mêmes valeurs : il n'y a
aucune communication à prévoir.

```python
import argparse
from mpi4py import MPI

parser = argparse.ArgumentParser(description="Simulation de diffusion de la chaleur")
parser.add_argument("--Nx", type=int, default=128, help="nombre de points en x")
args = parser.parse_args()

comm = MPI.COMM_WORLD
print(f"Rang {comm.Get_rank()} : Nx = {args.Nx}")
```

```console
$ mpirun -np 3 python simulation_mpi.py --Nx 256
Rang 1 : Nx = 256
Rang 2 : Nx = 256
Rang 0 : Nx = 256
```

Les arguments du programme se placent **après** le nom du script. Ceux
placés avant (comme `-np 3`) sont destinés à `mpirun`.

En cas d'erreur dans les arguments, chaque rang affiche le message puis
s'arrête, et `mpirun` termine le job : le message apparaît simplement
une fois par rang.

### Dans un script SLURM

Les arguments en ligne de commande sont très pratiques pour enchaîner
plusieurs exécutions dans un même job, par exemple pour une étude de
[scalabilité](../performance/scalabilite.md) :

```bash title="launch.slurm (extrait)"
# Scalabilité forte : même problème, de plus en plus de processus
for n in 1 2 4 8 16; do
    mpirun -np $n python simulation.py --Nx 1024 --Ny 1024
done
```

## Exercice

!!! example "Exercice — Paramétrer le parallélisme parfait"

    Reprenez votre solution de l'exercice
    [Parallélisme parfait](https://github.com/Maison-de-la-Simulation/HPC-DFE-Paris-Saclay/tree/master/exercices/mpi/python/embarrassingly_parallel)
    (`exercices/mpi/python/embarrassingly_parallel/main.py`), dans
    lequel le nombre total d'éléments `N` est écrit en dur dans le code.

    1. Ajoutez une option `-N` pour choisir le nombre total d'éléments,
       avec la valeur actuelle comme valeur par défaut.
    2. Ajoutez un interrupteur `--weak` : lorsqu'il est présent, `N`
       devient le nombre d'éléments **par rang**, pour réaliser une étude
       de scalabilité faible.
    3. Vérifiez l'aide avec `python main.py -h`, puis lancez le code avec
       1, 2 et 4 processus dans les deux modes.

??? success "Solution"

    ```python
    import argparse

    parser = argparse.ArgumentParser(description="Parallélisme parfait")
    parser.add_argument("-N", type=int, default=100000000,
                        help="nombre total d'éléments (par rang avec --weak)")
    parser.add_argument("--weak", action="store_true",
                        help="scalabilité faible : N est le nombre d'éléments par rang")
    args = parser.parse_args()

    # ... initialisation de MPI, number_of_ranks et rank ...

    if args.weak:
        local_N = args.N
    else:
        local_N = args.N // number_of_ranks
    ```

    ```bash
    mpirun -np 4 python main.py -N 10000000          # scalabilité forte
    mpirun -np 4 python main.py -N 10000000 --weak   # scalabilité faible
    ```

## Bilan

!!! success "À ce stade, vous savez"

    - passer des paramètres à un programme Python au lancement, sans
      modifier son code ;
    - déclarer des arguments typés, avec une valeur par défaut et une
      aide ;
    - utiliser les arguments positionnels, les noms courts, `nargs`,
      `choices` et les interrupteurs `store_true` ;
    - utiliser `argparse` avec `mpirun` et dans un script SLURM.
