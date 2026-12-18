#!/bin/bash
#SBATCH --job-name=master_dfe
#SBATCH --output=output
#SBATCH --error=error            # fichier qui réceptionne la sortie standard
#SBATCH --ntasks=40                # Nombre d'unité de calcul ou de processus MPI
#SBATCH --nodes=1
#SBATCH --exclusive
#SBATCH --time=00:10:00           # Temps souhaité pour la réservation
#SBATCH --partition=<partition>   # Partition des jobs courts : à adapter à votre calculateur

set -x

# Chargement de l'environnement Python du cours (NumPy, mpi4py) :
# à adapter à votre calculateur, par exemple : module load python openmpi

# Un seul thread par processus MPI pour les bibliothèques utilisées par NumPy
# (OpenMP, OpenBLAS, MKL, Accelerate) : sinon chaque rang peut lancer ses propres
# threads et on se retrouve avec plus de threads que de coeurs.
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1

mpirun -np 1 python3 main.py
mpirun -np 2 python3 main.py
mpirun -np 4 python3 main.py
mpirun -np 8 python3 main.py
mpirun -np 16 python3 main.py

