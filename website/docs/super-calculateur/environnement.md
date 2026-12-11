# 2. Connexion et gestion de l'environnement

## Connexion SSH

On se connecte au super-calculateur depuis un terminal avec la commande `ssh` :

```bash
ssh -XY <votre_login>@<adresse-du-calculateur>
```

L'adresse de la frontale est donnée par la documentation de votre
calculateur.

Vous arrivez alors sur la **frontale**, dans votre espace de stockage
`$HOME`.

!!! tip "Les options `-XY`"

    Elles activent le *X11 forwarding* : les fenêtres graphiques ouvertes
    sur le super-calculateur (une figure Matplotlib, par exemple) s'affichent sur votre
    écran.

## Gestion du quota disque

Une commande de quota indique l'espace disque et le nombre de fichiers
que vous utilisez, par rapport à votre quota. Son nom dépend du
calculateur (souvent `quota`, ou une commande propre au centre de calcul).
Par exemple :

```console
$ quota
Disk usage on home :
  quota:  8,4G    / 50G      (16%)
  files:  38 727  / 200 000  (19%)
Disk usage on workdir :
  quota:  160G     / 500G     (31%)
  files:  316 856  / 400 000  (79%)
```

## Éditer du code et transférer des fichiers

=== "Éditeurs (terminal)"

    Les éditeurs disponibles directement sur le super-calculateur fonctionnent dans le
    terminal : `vim`, `emacs`, `nano`.

    ```bash
    nano mon_script.py
    ```

=== "VS Code"

    Vous pouvez aussi vous connecter au super-calculateur depuis **Visual Studio Code**
    (extension *Remote - SSH*), ou depuis tout éditeur local permettant
    une connexion SSH distante. Vous éditez alors les fichiers du super-calculateur
    comme s'ils étaient sur votre ordinateur.

    ![Bouton de connexion distante de VS Code](../assets/images/super-calculateur/vscode-remote-ssh.png)

    :material-book-open-variant: [Guide VS Code du cours](https://github.com/Maison-de-la-Simulation/HPC-DFE-Paris-Saclay/blob/master/documentation/vscode.md)

=== "Transfert : scp"

    Les transferts de fichiers se font avec la commande `scp`, lancée
    **depuis votre ordinateur** :

    ```bash
    # De votre ordinateur vers le super-calculateur
    scp fichier.py <votre_login>@<adresse-du-calculateur>:~/

    # Du super-calculateur vers votre ordinateur
    scp <votre_login>@<adresse-du-calculateur>:~/resultats.png .
    ```

=== "Transfert : FileZilla"

    Le logiciel **FileZilla** permet de transférer des fichiers avec une
    interface graphique (protocole SFTP).

    ![Interface de FileZilla](../assets/images/super-calculateur/filezilla.jpg)

    :material-book-open-variant: [Guide super-calculateur du cours](https://github.com/Maison-de-la-Simulation/HPC-DFE-Paris-Saclay/blob/master/documentation/super-calculateur.md)

## Compilateurs, logiciels et bibliothèques : les modules

À la connexion, un super-calculateur fournit un environnement par défaut
qui n'est pas forcément adapté à votre usage. Les super-calculateurs
utilisent la notion de **module** pour charger ou décharger des
compilateurs, des logiciels ou des bibliothèques.

| Commande | Effet |
|---|---|
| `module list` | Affiche les modules actuellement chargés dans votre environnement |
| `module avail` | Liste tous les modules disponibles |
| `module load <module>` | Charge un module |
| `module unload <module>` | Décharge un module |
| `module purge` | Décharge tous les modules chargés |

Par exemple :

```bash
module avail
module load python
module list
module unload python
module purge
```

## L'environnement du cours

Pour ce cours, nous utiliserons **Python** avec les bibliothèques
suivantes :

- NumPy
- Matplotlib
- mpi4py

Selon le calculateur, ces bibliothèques sont fournies par des modules,
par exemple :

```bash
module load python openmpi
```

ou bien vous les installez vous-même dans un environnement virtuel ou
conda, comme sur votre ordinateur (voir [Installer le cours](../installation.md)) :

```bash
conda activate hpc
```

!!! tip "À faire à chaque connexion"

    Le chargement de l'environnement ne vaut que pour la session en cours :
    il faut le refaire à chaque connexion, et aussi dans vos scripts SLURM.

## Exercice 1 — Premiers pas sur un super-calculateur

!!! example "Exercice 1"

    Cet exercice a pour but de faire vos premiers pas sur un
    super-calculateur.

    :material-file-document: [Énoncé de l'exercice](https://github.com/Maison-de-la-Simulation/HPC-DFE-Paris-Saclay/blob/master/exercices/super-calculateur/1_start.md)

    Vous pouvez aussi l'ouvrir directement sur le super-calculateur, ou dans votre
    éditeur :

    ```bash
    vim exercices/super-calculateur/1_start.md
    ```
