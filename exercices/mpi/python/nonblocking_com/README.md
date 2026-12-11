# Exercice 5 : communications point à point non bloquantes

Cet exercice met en pratique l'utilisation des communications non-bloquantes `isend` et `irecv`.
Pour cela, l'exercice reprend le principe de l'anneau de communication implémenté  dans l'exercice précédent.

## Consignes

1. Ajoutez les appels à `isend` et `irecv` en prenant soin de placer les bons paramètres.

Pour rappel, voici la syntaxe des fonctions `isend` et `irecv` :

```python
request = comm.isend(message, dest=..., tag=...)
request = comm.irecv(source=..., tag=...)
```

2. Ajoutez les appels à `wait` pour finaliser les communications et récupérer le message envoyé.

Pour rappel, voici la syntaxe de la fonction `wait` :

```python
message = request.wait()
```

3. Executez le code comme pour l'exercice précédent en variant le nombre de processus `N` :

```bash
mpirun -np N ./executable
```

## Rappel

Vous pouvez utiliser l'exemple de script SLURM suivant pour exécuter votre code sur un noeud de calcul :

```bash
#!/bin/bash
#SBATCH --job-name=master_dfe
#SBATCH --output=output
#SBATCH --error=error            # fichier qui réceptionne la sortie standard
#SBATCH --ntasks=1                # Nombre d'unité de calcul ou de processus MPI
#SBATCH --time=00:10:00           # Temps souhaité pour la réservation
#SBATCH --partition=<partition>   # Partition des jobs courts : à adapter à votre calculateur

# Chargement de l'environnement Python du cours (NumPy, mpi4py) :
# à adapter à votre calculateur, par exemple : module load python openmpi

mpirun -np 1 python3 main.py
```

Pour rappel, on exécute le script avec la commande `sbatch` :

```bash
sbatch launch.slurm
```

Vous pouvez modifier le paramètre `--ntasks` pour exécuter votre code avec plusieurs processus MPI.