# II. Prise en main d'un super-calculateur

Ce chapitre vous apprend à utiliser concrètement un super-calculateur :
s'y connecter, préparer son environnement et lancer des calculs via un
ordonnanceur de tâches.

## Un super-calculateur sous SLURM

Ce chapitre s'appuie sur un super-calculateur dont les jobs sont gérés par
l'ordonnanceur **SLURM**, comme c'est le cas de la plupart des
super-calculateurs du monde, même les plus gros : ce que vous apprendrez
ici vous servira ailleurs.

Certains éléments dépendent en revanche de chaque calculateur : l'adresse
de connexion, les noms des partitions, des espaces de stockage et des
modules. Ils sont notés entre chevrons dans le cours (par exemple
`<partition>`) : reportez-vous à la documentation utilisateur de votre
calculateur pour les connaître.

!!! danger "Conditions d'utilisation"

    Les ressources de calcul mises à votre disposition sont en général
    **réservées à un usage en lien avec vos études**, et en aucun cas à des
    usages personnels ou professionnels. Respectez la charte d'utilisation
    de votre centre de calcul.

## Objectifs

À la fin de ce chapitre, vous saurez :

- décrire l'architecture d'un super-calculateur : frontale, nœuds de
  calcul, partitions, espaces de stockage ;
- vous connecter à un super-calculateur en SSH, transférer des fichiers et éditer du code ;
- gérer votre environnement logiciel avec les **modules** ;
- écrire un script **SLURM**, le soumettre et suivre son exécution.

## Plan du chapitre

<div class="grid cards" markdown>

-   __1. Architecture__

    ---

    Frontale, ordonnanceur, ressources de calcul, partitions et espaces
    de stockage.

    [:octicons-arrow-right-24: Lire](architecture.md)

-   __2. Connexion et environnement__

    ---

    SSH, quotas, éditeurs, transfert de fichiers et modules.
    **Exercice 1.**

    [:octicons-arrow-right-24: Lire](environnement.md)

-   __3. SLURM et premier job__

    ---

    Scripts SLURM, soumission et suivi des jobs.
    **Exercice 2.**

    [:octicons-arrow-right-24: Lire](slurm.md)

</div>
