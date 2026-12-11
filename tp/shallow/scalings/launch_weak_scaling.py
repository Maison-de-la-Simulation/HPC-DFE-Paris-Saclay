import os

number_of_cores = [1,2,4,8,16,32,40,64,80]

for cores in number_of_cores:

    folder = "cores_{:02d}".format(cores)
    nodes = 1 + int((cores - 1) / 40)

    print("Case: {} {}".format(cores, nodes))

    os.makedirs(folder)

    os.chdir(folder)

    script = "#!/bin/bash \n"
    script += "#SBATCH --job-name=weak_{} \n".format(cores)
    script += "#SBATCH --output=output \n"
    script += "#SBATCH --error=error \n"
    script += "#SBATCH --ntasks={}                # Nombre d'unité de calcul ou de processus MPI \n".format(cores)
    script += "#SBATCH --nodes={}                # Nombre d'unité de calcul ou de processus MPI \n".format(nodes)
    script += "#SBATCH --time=00:01:00           # Temps souhaité pour la réservation \n"
    script += "#SBATCH --partition=<partition>   # Partition des jobs courts : à adapter à votre calculateur \n"
    script += "# Chargement de l'environnement Python du cours (NumPy, mpi4py) : \n"
    script += "# à adapter à votre calculateur, par exemple : module load python openmpi \n"
    script += "set -x \n"
    script += "cd ${SLURM_SUBMIT_DIR} \n"
    script += "mpirun -np {} python3 ../../shallow_water.py -N {} -i 100 -o 0 \n".format(cores,1280000*cores)

    fp = open("launch.sh".format(folder), 'w')
    fp.write(script)
    fp.close()

    os.system("sbatch launch.sh".format(folder))

    os.chdir("../")