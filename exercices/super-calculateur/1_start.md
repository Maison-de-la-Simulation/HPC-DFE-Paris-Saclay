# Exercice pour la prise en main d'un super-calculateur

Le but de cet exercice est de faire vos premiers pas sur un super-calculateur.
Les commandes ci-dessous sont valables sur la plupart des calculateurs ; les adresses,
les noms des espaces de stockage et les noms des modules dépendent en revanche de votre
calculateur : reportez-vous à sa documentation.

1) Connectez-vous au super-calculateur en utilisant votre *login* et l'adresse de sa frontale :

```bash
ssh -XY <login>@<adresse-du-calculateur>
```

Vous êtes maintenant connecté.e à la frontale (*login nodes*) dans l'espace `$HOME`.
Si c'est votre première connexion avec le mot de passe par défaut, vous devez le changer en utilisant la commande :

```bash
passwd
```

2) Affichez votre quota disque. La commande dépend du calculateur (souvent `quota`, ou une commande
propre au centre de calcul indiquée dans sa documentation) :

```bash
quota
```

3) Rendez-vous dans votre espace de travail, plus approprié pour ce cours que le `$HOME`.
Son nom dépend du calculateur (`$WORK`, `$WORKDIR`, `$SCRATCH`…) :

```bash
cd $WORK
```

Vous pouvez vérifier où vous vous trouver en utilisant la commande `pwd`

4) Nous allons maintenant télécharger dans votre espace de travail le repository du cours en faisant :

```bash
wget https://github.com/Maison-de-la-Simulation/HPC-DFE-Paris-Saclay/archive/refs/heads/master.zip
```

Une fois téléchargé, vous pouvez le décompresser en faisant :

```bash
unzip master.zip
```

Vous pouvez maintenant supprimer l'archive.

5) avant de démarrer le cours, nous allons jouer un peu avec les modules.
Utilisez la commande `module avail` pour afficher tous les modules disponibles et regarder la liste des modules disponibles.

6) Cherchez dans cette liste un module Python, puis chargez-le, par exemple :

```bash
module load python
```

7) Regarder tous vos modules chargés en utilisant la commande :

```
module list
```

Vérifiez bien que le module Python est chargé.

8) Utilisez la commande `module purge` pour décharger tous les modules.

```
module purge
```

En refaisant un `module list`, vous pouvez vérifier que tous les modules ont bien été déchargés.

9) Le cours étant basé sur Python, il vous faut un environnement contenant NumPy, Matplotlib et mpi4py.
Selon votre calculateur, il peut être fourni par des modules (par exemple `module load python openmpi`)
ou installé par vos soins dans un environnement virtuel ou conda (voir la page
[Installer le cours](https://maison-de-la-simulation.github.io/HPC-DFE-Paris-Saclay/installation.html)).
Chargez cet environnement et vérifiez que mpi4py est disponible :

```bash
python -c "import mpi4py; print(mpi4py.__version__)"
```

Dans la suite du cours, il faudra charger cet environnement à chaque connexion, ainsi que dans vos scripts Slurm.

10) Nous allons testé que tout fonctionne bien en lançant un premier programme Python.
Écrivez un programme Python écrivant "Hello World" dans un fichier `hello.py` et exécutez-le sur la frontale en faisant :

```bash
python hello.py
```
