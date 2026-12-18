# Exercice 2 : Parallelisme parfait

Ce deuxième exercice va mettre en pratique la notion de partage du travail dans le cadre d'un parallélisme parfait.
Chaque rang va recevoir une quantité de travail indépendante à effectuer.
La quantité de travail est bien répartie entre les processus.
Le temps total sera mesuré avec la fonction MPI correspondante.
Pour cela, nous repartons de l'exercice précédent. 

## Consignes

1. Calculez le nombre d'éléments sur chaque processus `local_N` en fonction du nombre total `N` et du nombre de rangs `number_of_ranks`.

2. Nous allons maintenant créer 3 tableaux numpy A, B et C initialisés aléatoirement de taille `local_N`

```python
A = np.random.rand(local_N)
B = np.random.rand(local_N)
C = np.random.rand(local_N)
```

Après cette étape, nous effectuons une boucle de calcul sur ces tableaux :

```python
A = 2.9*B + 5.2*C + 265.7*B*C + B**2 + C**2
```

Écrite telle quelle, cette expression crée un nouveau tableau temporaire de taille `local_N` pour chaque opération (`*`, `+`, `**`) :
Python évalue l'expression opération par opération et NumPy alloue un tableau pour chaque résultat intermédiaire.
Ces allocations et les nombreux passages en mémoire qu'elles entraînent ralentissent fortement le calcul.
Le code fourni effectue donc le même calcul en écrivant les résultats dans des tableaux existants (`A` et un tableau de travail `T` alloué une seule fois),
grâce à l'argument `out=` des fonctions NumPy et aux opérateurs en place (`+=`, `*=`) :

```python
T = np.empty(local_N)  # tableau de travail, alloué une seule fois

np.multiply(B, 2.9, out=A)                       # A  = 2.9*B
np.multiply(C, 5.2, out=T);  A += T              # A += 5.2*C
np.multiply(B, C, out=T); T *= 265.7; A += T     # A += 265.7*B*C
np.multiply(B, B, out=T);  A += T                # A += B**2
np.multiply(C, C, out=T);  A += T                # A += C**2
```

Attention : `A = A + T` crée un nouveau tableau, alors que `A += T` modifie directement `A`.

3. Utilisez la fonction MPI du temps `MPI.Wtime()` pour calculer le *timer* avant et après la boucle de calcul.

4. Mettre à jour l'affichage du temps de calcul pour chaque rang en utilisant les variables de temps avant et après le calcul.

5. Testez votre code en utilisant 1, 2 puis 4 processus jusqu'au maximum de votre ordinateur et observez l'effet sur le temps de calcul

```bash
# Exemple pour N processus
mpirun -np N python main.py
```

Certaines fonctions de NumPy (par exemple `np.dot` ou `np.linalg`) s'appuient sur des bibliothèques capables de lancer plusieurs *threads*.
Pour que chaque processus MPI n'utilise qu'un seul coeur et que les mesures de temps soient fiables, exportez avant de lancer le code :

```bash
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1  # macOS (Accelerate)
```

Ces variables sont déjà définies dans le script SLURM fourni.

6. Avec 4 processus, choisissez un nombre important d'éléments pour faire durer l'exécution plusieurs secondes 
et observer l'effet sur les tâches de votre système (via `top` ou `htop` par exemple)

7. Lancez le code sur un noeud de calcul en utilisant le script SLURM fourni `launch.slurm` (pensez à adapter la partition et le chargement de l'environnement à votre calculateur). Modifiez le nombre de tâches dans le script SLURM et observez l'effet sur le temps de calcul.