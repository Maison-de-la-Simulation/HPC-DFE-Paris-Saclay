# Communication point à point sendrecv

Cet exercice présente le fonctionnement des communications
bloquantes de type `sendrecv`.
On illustre ici son fonctionnement par une communication en anneau.
Chaque processus envoie un message à son voisin de rang supérieur
et reçoit de son voisin de rang inférieur.
On effectue un anneau périodique, ce qui signifie que le processus 0 reçoit du dernier processus. Inversement, le dernier processus doit envoyer au premier processus.

On fait en sorte que chaque rang envoie au rang supérieur la valeur de son propre **rang**.

## Consignes

1. On va stocker dans la variable `send_rank` à qui on envoie le message et dans `recv_rank` de qui on reçoit.
La première étape consiste à déterminer le contenu de ces variables pour chaque rang pour effectuer l'anneau de communication décrit en introduction.

```python
if rank == 0:
    send_rank = ???
    recv_rank = ???
elif rank == number_of_ranks - 1:
    send_rank = ???
    recv_rank = ???
else:
    send_rank = ???
    recv_rank = ???
```

2. Complétez ensuite la fonction `sendrecv` pour effectuer l'anneau de communication décrit en introduction. Rappelez-vous que chaque processus envoie son propre numéro de rang au suivant.

Pour rappel, la fonction `sendrecv` s'écrit de la manière suivante :

```python
recv_message = comm.sendrecv(message, dest=..., sendtag=..., source=..., recvtag=...)
```

où :

- `message` est la variable à envoyer ;
- `dest` est le rang destinataire et `sendtag` le tag du message envoyé ;
- `source` est le rang émetteur du message à recevoir et `recvtag` le tag attendu.

Comme toutes les fonctions en minuscules, `sendrecv` **renvoie** le message reçu : il n'y a pas de variable de réception à préparer ni à passer en argument.


3. Exécutez le code sur au moins 2 processus pour que l'exécution soit intéressante. Faites varier ce nombre.

```bash
mpirun -np 4 python main.py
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