# Installer le cours sur son ordinateur

Les exercices et les TPs fonctionnent sur un super-calculateur, où les
outils sont en général fournis sous forme de modules. Pour travailler aussi sur votre ordinateur, il
faut installer quelques outils, puis récupérer le dépôt du cours.

## Ce qu'il faut installer

| Outil | Rôle |
|---|---|
| **Git** | Récupérer le dépôt du cours et le mettre à jour |
| **Python 3** (3.10 ou plus récent) | Exécuter les exercices et les TPs |
| **Une implémentation de MPI** (Open MPI) | Fournir la commande `mpirun` et la bibliothèque MPI |
| **NumPy, Matplotlib, SciPy, mpi4py** | Les bibliothèques Python utilisées dans tout le cours |
| **h5py, VTK** (facultatifs) | h5py pour le chapitre HDF5 et le TP Kelvin-Helmholtz, VTK pour le TP Mandelbulb |
| **HDF5 parallèle** (facultatif) | Écrire un fichier HDF5 en parallèle, pour le chapitre [HDF5](hdf5/index.md) |
| **mpi4py-fft** (facultatif) | FFT distribuées, pour la version MPI du TP Kelvin-Helmholtz |
| **ParaView** (facultatif) | Visualiser les résultats en 3D (TPs Mandelbulb, Marble et Kelvin-Helmholtz) |

## 1. Installer Git, Python et MPI

!!! tip "Vous utilisez Anaconda ?"

    conda installe lui-même Python et MPI dans son environnement. Dans
    cette étape, il vous suffit d'installer **Git**, puis de suivre
    l'onglet **Anaconda / conda** de l'[étape 3](#3-installer-les-bibliotheques-python).
    Sous Windows, installez quand même WSL comme décrit ci-dessous : c'est
    la solution conseillée, aussi avec conda.

Choisissez l'onglet de votre système :

=== ":material-linux: Linux"

    Sur **Ubuntu** ou **Debian**, dans un terminal :

    ```bash
    sudo apt update
    sudo apt install git python3 python3-venv python3-pip openmpi-bin libopenmpi-dev
    ```

    Le paquet `libopenmpi-dev` est nécessaire pour installer mpi4py.

    ??? note "Autres distributions"

        Sur **Fedora** :

        ```bash
        sudo dnf install git python3 python3-devel openmpi openmpi-devel
        module load mpi/openmpi-x86_64      # à refaire dans chaque terminal
        ```

        Sur **Arch Linux** :

        ```bash
        sudo pacman -S git python openmpi
        ```

=== ":material-apple: macOS"

    On utilise le gestionnaire de paquets [Homebrew](https://brew.sh/).

    1. Installez les outils de développement d'Apple, puis Homebrew, en
       suivant les instructions de [brew.sh](https://brew.sh/) :

        ```bash
        xcode-select --install
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
        ```

    2. Installez Git, Python et Open MPI :

        ```bash
        brew install git python open-mpi
        ```

=== ":material-microsoft-windows: Windows"

    Sous Windows, le plus simple est d'utiliser **WSL** (*Windows
    Subsystem for Linux*) : un vrai Linux Ubuntu, intégré à Windows. Vous
    utilisez alors exactement les mêmes commandes que sur Linux et sur
    un super-calculateur.

    1. Ouvrez **PowerShell en tant qu'administrateur** (clic droit sur le
       menu Démarrer, puis *Terminal (administrateur)*) et lancez :

        ```powershell
        wsl --install
        ```

        Redémarrez l'ordinateur quand c'est demandé.

    2. Ouvrez l'application **Ubuntu** depuis le menu Démarrer. Au premier
       lancement, choisissez un nom d'utilisateur et un mot de passe Linux.

    3. Dans ce terminal Ubuntu, suivez l'onglet **Linux** :

        ```bash
        sudo apt update
        sudo apt install git python3 python3-venv python3-pip openmpi-bin libopenmpi-dev
        ```

    Toutes les commandes de la suite de cette page se lancent dans le
    terminal **Ubuntu**.

    :material-book-open-variant: [Installer WSL (Microsoft)](https://learn.microsoft.com/windows/wsl/install)

    ??? note "Sans WSL : MS-MPI"

        Il est possible d'installer MPI directement sous Windows avec
        [Microsoft MPI](https://learn.microsoft.com/message-passing-interface/microsoft-mpi).
        La commande de lancement est alors `mpiexec -n 4` au lieu de
        `mpirun -np 4`. Cette solution est déconseillée pour ce cours :
        les commandes diffèrent de celles des super-calculateurs et des énoncés.

## 2. Récupérer le dépôt du cours

Placez-vous dans le dossier où vous voulez ranger le cours, puis :

```bash
git clone https://github.com/Maison-de-la-Simulation/HPC-DFE-Paris-Saclay.git
cd HPC-DFE-Paris-Saclay
```

Le dossier `HPC-DFE-Paris-Saclay` contient tout le cours : `exercices/`,
`tp/`, `documentation/`…

!!! tip "Sous Windows avec WSL"

    Clonez le dépôt **dans votre dossier Linux** (par exemple
    `~/HPC-DFE-Paris-Saclay`), et non dans un dossier Windows
    (`/mnt/c/...`) : l'accès aux fichiers y est beaucoup plus rapide.

## 3. Installer les bibliothèques Python

Les bibliothèques du cours sont :

- **nécessaires à tout le cours** : NumPy, Matplotlib, SciPy et mpi4py ;
- **facultatives**, selon l'exercice ou le TP :
    - **h5py**, pour le chapitre et l'exercice [HDF5](hdf5/index.md) et pour
      le TP Kelvin-Helmholtz ;
    - **VTK**, uniquement pour le TP Mandelbulb.

Choisissez l'onglet correspondant à votre installation de Python :

=== ":material-language-python: pip (environnement virtuel)"

    On installe les bibliothèques dans un **environnement virtuel**, propre
    au cours, pour ne pas toucher au Python du système :

    ```bash
    # Création de l'environnement (une seule fois)
    python3 -m venv .venv

    # Activation (à refaire dans chaque nouveau terminal)
    source .venv/bin/activate

    # Installation des bibliothèques du cours
    pip install -r requirements.txt
    ```

    Quand l'environnement est activé, son nom `(.venv)` apparaît au début de
    la ligne de commande.

    Le fichier `requirements.txt`, à la racine du dépôt, contient toutes les
    bibliothèques listées ci-dessus. Vous pouvez retirer les lignes `h5py`
    et `vtk` si vous n'en avez pas besoin. Chaque TP a aussi son propre
    fichier `requirements.txt`, si vous ne voulez installer que ce dont il
    a besoin :

    ```bash
    pip install -r tp/mandelbulb/requirements.txt
    ```

    !!! note "h5py et l'écriture parallèle"

        La version de h5py installée par pip ne gère pas l'écriture parallèle
        de fichiers HDF5. Elle suffit pour la plupart du cours ; pour la
        version parallèle, voir l'[étape 4](#4-installer-hdf5-en-version-parallele-facultatif).

=== ":material-snake: Anaconda / conda"

    Avec [Anaconda](https://www.anaconda.com/download) ou
    [Miniforge](https://conda-forge.org/download/), on crée un
    **environnement conda** propre au cours, nommé ici `hpc`. Le canal
    `conda-forge` fournit toutes les bibliothèques, **y compris Open MPI** :
    pas besoin d'installer MPI à part.

    Sous **Linux**, **macOS** ou **WSL**, dans un terminal (sous Windows
    natif : *Anaconda Prompt*, voir plus bas) :

    ```bash
    # Création de l'environnement (une seule fois)
    conda create -n hpc -c conda-forge python numpy matplotlib scipy mpi4py openmpi h5py vtk

    # Activation (à refaire dans chaque nouveau terminal)
    conda activate hpc
    ```

    Quand l'environnement est activé, son nom `(hpc)` apparaît au début de
    la ligne de commande. Vous pouvez retirer `h5py` et `vtk` de la
    commande si vous n'en avez pas besoin.

    !!! warning "N'installez pas mpi4py avec pip dans un environnement conda"

        `pip install mpi4py` compilerait mpi4py avec le MPI du système, et
        non avec celui de conda : les deux se mélangent et les programmes
        plantent ou tournent sur un seul processus. Dans l'environnement
        `hpc`, installez les bibliothèques avec `conda install -c conda-forge ...`.

    Vérifiez que `mpirun` est bien celui de l'environnement conda :

    ```bash
    which mpirun    # doit afficher un chemin contenant envs/hpc
    ```

    ??? note "Anaconda sous Windows, sans WSL"

        Open MPI n'existe pas pour Windows. Dans l'*Anaconda Prompt*, on
        utilise à la place Microsoft MPI, fourni par conda-forge :

        ```bash
        conda create -n hpc -c conda-forge python numpy matplotlib scipy mpi4py msmpi h5py vtk
        conda activate hpc
        ```

        La commande de lancement est alors `mpiexec -n 4 python main.py`
        au lieu de `mpirun -np 4 python main.py`. Comme pour MS-MPI à
        l'étape 1, cette solution fonctionne pour les exercices mais reste
        déconseillée : les commandes diffèrent de celles des
        super-calculateurs et des énoncés, et les étapes 4 et 5 ne sont pas
        disponibles. Préférez installer Miniforge **dans WSL**.

## 4. Installer HDF5 en version parallèle (facultatif)

Cette étape n'est nécessaire que pour **l'écriture parallèle** de fichiers
HDF5, vue dans le chapitre [HDF5](hdf5/index.md) et utilisée par la
version MPI du TP Kelvin-Helmholtz. Le reste du cours
fonctionne avec le h5py installé à l'étape 3.

L'écriture parallèle demande une version de h5py **compilée avec MPI**,
ce que pip ne fournit pas : il faut d'abord installer la bibliothèque
HDF5 en version parallèle, puis recompiler h5py avec elle. Lancez ces
commandes avec l'environnement `.venv` activé. Avec Anaconda, une seule
commande suffit : voir l'encadré « Avec conda » plus bas.

=== ":material-linux: Linux"

    Sur **Ubuntu** ou **Debian** :

    ```bash
    # 1. HDF5 parallèle, et les outils h5ls et h5dump
    sudo apt install libhdf5-openmpi-dev hdf5-tools

    # 2. Compilation de h5py avec MPI
    export HDF5_DIR=/usr/lib/$(uname -m)-linux-gnu/hdf5/openmpi
    CC=mpicc HDF5_MPI="ON" pip install --no-binary=h5py --no-cache-dir --force-reinstall h5py
    ```

=== ":material-apple: macOS"

    ```bash
    # 1. HDF5 parallèle (fournit aussi h5ls et h5dump)
    brew install hdf5-mpi

    # 2. Vérification : ce fichier doit exister
    ls $(brew --prefix hdf5-mpi)/lib/libhdf5.dylib

    # 3. Compilation de h5py avec MPI
    export HDF5_DIR=$(brew --prefix hdf5-mpi)
    CC=mpicc HDF5_MPI="ON" pip install --no-binary=h5py --no-cache-dir --force-reinstall h5py
    ```

    `brew --prefix hdf5-mpi` renvoie un chemin **même si le paquet n'est
    pas installé**. Si l'étape 1 a échoué, l'étape 3 s'arrête avec
    `Unable to load dependency HDF5` : d'où la vérification de l'étape 2.

=== ":material-microsoft-windows: Windows"

    Dans le terminal **Ubuntu** de WSL, suivez l'onglet **Linux**.

Les options `--force-reinstall` et `--no-cache-dir` obligent pip à
recompiler h5py, au lieu de garder la version standard installée à
l'étape 3. Vérifiez ensuite que h5py gère MPI :

```bash
python -c "import h5py; print(h5py.get_config().mpi)"   # doit afficher True
```

??? note "Avec conda"

    conda-forge fournit directement une version de h5py compilée avec MPI.
    Avec l'environnement `hpc` activé :

    ```bash
    conda install -c conda-forge "h5py=*=mpi_openmpi*"
    ```

:material-book-open-variant: [h5py et MPI (documentation officielle)](https://docs.h5py.org/en/stable/mpi.html)

## 5. Installer mpi4py-fft (facultatif)

[mpi4py-fft](https://mpi4py-fft.readthedocs.io/) calcule des **FFT
distribuées** entre plusieurs processus MPI. Il ne sert que pour la version
MPI du TP Kelvin-Helmholtz, où il permet de résoudre l'équation de Poisson
sans rassembler tout le domaine sur un seul processus (voir le chapitre
[FFT distribuée](fft/index.md)).

mpi4py-fft s'appuie sur la bibliothèque [FFTW](https://www.fftw.org/), qu'il
faut installer avant le paquet Python. Lancez ces commandes avec
l'environnement `.venv` activé. Avec Anaconda, une seule commande suffit :
voir l'encadré « Avec conda » plus bas.

=== ":material-linux: Linux"

    Sur **Ubuntu** ou **Debian** :

    ```bash
    sudo apt install libfftw3-dev
    pip install mpi4py-fft
    ```

=== ":material-apple: macOS"

    ```bash
    brew install fftw
    pip install mpi4py-fft
    ```

=== ":material-microsoft-windows: Windows"

    Dans le terminal **Ubuntu** de WSL, suivez l'onglet **Linux**.

Vérifiez ensuite l'installation :

```bash
python -c "import mpi4py_fft; print(mpi4py_fft.__version__)"
```

??? note "Avec conda"

    conda-forge fournit mpi4py-fft avec FFTW, en une seule commande. Avec
    l'environnement `hpc` activé :

    ```bash
    conda install -c conda-forge mpi4py-fft
    ```

## 6. Installer ParaView (facultatif)

[ParaView](https://www.paraview.org/) est un logiciel libre de visualisation
de données scientifiques, très utilisé en calcul haute performance. Dans ce
cours, il sert à visualiser en 3D les résultats des TPs Mandelbulb et Marble
(fichiers `.vtk`) et l'évolution complète du TP Kelvin-Helmholtz (script
`stack.py`).
Il s'installe comme une application classique, en dehors de l'environnement
Python. Son utilisation est présentée dans le chapitre
[Visualisation avec ParaView](paraview/index.md).

=== ":material-linux: Linux"

    Téléchargez la version Linux sur la
    [page de téléchargement de ParaView](https://www.paraview.org/download/),
    décompressez l'archive, puis lancez `bin/paraview`.

    La plupart des distributions proposent aussi un paquet, souvent moins
    récent :

    ```bash
    sudo apt install paraview
    ```

=== ":material-apple: macOS"

    Téléchargez l'image disque (`.dmg`) sur la
    [page de téléchargement de ParaView](https://www.paraview.org/download/),
    en choisissant la version adaptée à votre processeur (Apple Silicon ou
    Intel), ou installez-le avec Homebrew :

    ```bash
    brew install --cask paraview
    ```

=== ":material-microsoft-windows: Windows"

    Téléchargez et lancez l'installeur Windows (`.msi`) sur la
    [page de téléchargement de ParaView](https://www.paraview.org/download/).

    ParaView s'installe **sous Windows**, pas dans WSL. Pour ouvrir un
    fichier produit dans WSL, passez par le dossier Linux, accessible depuis
    l'explorateur Windows à l'adresse `\\wsl$\Ubuntu\home\<votre_login>`.

Sur un super-calculateur, il est plus simple de rapatrier les fichiers sur votre ordinateur
(avec `scp` ou FileZilla, voir
[Connexion et environnement](super-calculateur/environnement.md)) et de les
ouvrir avec votre ParaView local.

## 7. Vérifier l'installation

Vérifiez que MPI est disponible, puis lancez la correction de l'exercice 1
sur 4 processus :

```bash
mpirun --version

cd exercices/mpi/python/initialization/correction
mpirun -np 4 python main.py
```

Vous devez obtenir quatre lignes, dans un ordre quelconque :

```text
Je suis le rang  0 sur 4
Je suis le rang  3 sur 4
Je suis le rang  1 sur 4
Je suis le rang  2 sur 4
```

Si c'est le cas, votre installation est prête.

## 8. Mettre à jour le dépôt

Le cours évolue pendant l'année. Pour récupérer les dernières versions,
depuis le dossier du dépôt :

```bash
git pull
```

!!! warning "Travaillez dans vos propres fichiers"

    Si vous modifiez les fichiers du dépôt, `git pull` peut entrer en
    conflit avec les mises à jour. Le plus simple est de copier un
    exercice avant de le modifier, ou de travailler dans un dossier à part.

## Problèmes fréquents

??? question "`mpirun: command not found`"

    MPI n'est pas installé, ou pas dans le `PATH`. Reprenez l'étape 1. Sur
    Fedora, n'oubliez pas `module load mpi/openmpi-x86_64`.

??? question "`There are not enough slots available in the system`"

    Vous demandez plus de processus que votre ordinateur n'a de cœurs.
    Réduisez le nombre de processus, ou autorisez le partage des cœurs avec
    l'option `--oversubscribe` :

    ```bash
    mpirun --oversubscribe -np 8 python main.py
    ```

??? question "L'installation de mpi4py échoue"

    mpi4py a besoin des fichiers de développement de MPI pour s'installer.
    Sous Linux, vérifiez que le paquet `libopenmpi-dev` (Ubuntu) ou
    `openmpi-devel` (Fedora) est installé, puis relancez
    `pip install mpi4py`.

??? question "`ModuleNotFoundError: No module named 'mpi4py'`"

    L'environnement n'est pas activé dans ce terminal. Relancez
    `source .venv/bin/activate` depuis le dossier du dépôt, ou
    `conda activate hpc` avec Anaconda.

??? question "Avec conda, chaque processus affiche `Je suis le rang 0 sur 1`"

    `mpirun` et mpi4py ne viennent pas de la même installation de MPI :
    en général, `mpirun` est celui du système, et mpi4py celui de conda.
    Vérifiez avec `which mpirun` que la commande vient de l'environnement
    `hpc` (le chemin doit contenir `envs/hpc`). Sinon, installez Open MPI
    dans l'environnement :

    ```bash
    conda install -c conda-forge openmpi
    ```

    Vérifiez aussi que mpi4py n'a pas été installé avec pip : dans
    `conda list mpi4py`, la dernière colonne doit indiquer `conda-forge`
    et non `pypi`.

??? question "`Unable to load dependency HDF5` en compilant h5py"

    La bibliothèque HDF5 parallèle n'est pas installée, ou `HDF5_DIR` ne
    pointe pas vers elle. Reprenez l'étape 4 et vérifiez que le fichier
    `libhdf5` existe bien dans le dossier `lib` de `HDF5_DIR`.

??? question "`h5py was built without MPI support, can't use mpio driver`"

    h5py est installé en version standard. Recompilez-le en suivant
    l'étape 4, avec les options `--force-reinstall` et `--no-cache-dir`.

??? question "L'installation de mpi4py-fft échoue"

    La bibliothèque FFTW n'est pas installée, ou pip ne la trouve pas.
    Reprenez l'étape 5 en installant FFTW avant `pip install mpi4py-fft`,
    ou utilisez la commande conda.

??? question "Sous macOS, un message `shmem: mmap: an error occurred`"

    Cet avertissement d'Open MPI est sans conséquence : le programme
    s'exécute normalement. Pour le faire disparaître, lancez avant
    `mpirun` :

    ```bash
    export TMPDIR=/tmp
    ```
