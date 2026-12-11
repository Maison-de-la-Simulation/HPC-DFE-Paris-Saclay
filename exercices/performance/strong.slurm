#!/bin/bash
#SBATCH --job-name=master_dfe
#SBATCH --output=output_strong
#SBATCH --error=error_strong            # fichier qui réceptionne la sortie standard
#SBATCH --ntasks=40                # Nombre d'unité de calcul ou de processus MPI
#SBATCH --nodes=1
#SBATCH --exclusive
#SBATCH --time=00:10:00           # Temps souhaité pour la réservation
#SBATCH --partition=<partition>   # Partition des jobs courts : à adapter à votre calculateur

# Chargement de l'environnement Python du cours (NumPy, mpi4py) :
# à adapter à votre calculateur, par exemple : module load python openmpi
mpirun -np 1 python3 main.py -N 320000000
mpirun -np 2 python3 main.py -N 320000000
mpirun -np 4 python3 main.py -N 320000000
mpirun -np 8 python3 main.py -N 320000000
mpirun -np 16 python3 main.py -N 320000000
mpirun -np 20 python3 main.py -N 320000000
