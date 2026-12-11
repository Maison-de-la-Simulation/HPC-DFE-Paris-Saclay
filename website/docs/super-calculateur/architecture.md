# 1. Architecture d'un super-calculateur

## Frontale, ordonnanceur et nœuds de calcul

--8<-- "super-calculateur/architecture.svg"

- Vous vous connectez d'abord sur la **frontale** (*login node*) : c'est
  un serveur **partagé** qui accueille les utilisateurs. Il permet de
  gérer son environnement et d'exécuter de petits scripts.
- Pour faire tourner un programme, on ne l'exécute pas directement comme
  sur son ordinateur : on le **soumet à un ordonnanceur** de tâches.
- Le rôle de l'ordonnanceur est de gérer l'allocation des ressources de
  calcul pour l'ensemble des utilisateurs, en respectant des règles de
  priorité et en maximisant le taux d'occupation du super-calculateur.
- L'ordonnanceur utilisé dans ce cours, et sur la plupart des
  super-calculateurs, s'appelle **SLURM**.

!!! warning "Ne calculez pas sur la frontale"

    La frontale est partagée par tous les utilisateurs. Un calcul lourd
    lancé directement dessus la ralentit pour tout le monde : les calculs
    passent toujours par l'ordonnanceur.

## Les ressources de calcul

Un super-calculateur se compose de plusieurs types de nœuds. Par exemple,
pour un calculateur universitaire de taille moyenne :

| Type de nœud | Nombre | Équipement |
|---|---|---|
| CPU | quelques centaines | 2 processeurs de quelques dizaines de cœurs chacun |
| Hybride GPU | quelques dizaines | 1 à 8 GPU par nœud |

La documentation de votre calculateur décrit précisément ses nœuds. Pour
des raisons d'économie d'énergie, tous les nœuds ne sont pas forcément
allumés.

!!! info "Dans ce cours"

    Nous n'utiliserons que les **nœuds CPU**.

## Les partitions

Les ressources de calcul sont en général divisées en **partitions**, qui
ont chacune leurs propriétés (durée maximale, nombre de nœuds, type de
matériel…). Par exemple, un calculateur peut proposer les partitions CPU
suivantes :

| Partition | Usage |
|---|---|
| `cpu_short` | Jobs courts (1 h maximum, par exemple) |
| `cpu_long` | Jobs longs |
| `gpu` | Jobs sur les nœuds GPU |

Les noms et les fonctions des partitions changent d'un calculateur à
l'autre, mais le principe reste le même. Dans les scripts de ce cours, la
partition est notée `<partition>` : remplacez-la par une partition de
votre calculateur adaptée aux **jobs courts**.

La commande `sinfo` affiche les informations sur les partitions :

```bash
sinfo
```

## Les espaces de stockage

Tous les super-calculateurs donnent accès à plusieurs **espaces de
stockage** (*file systems*), chacun avec un rôle précis :

| Espace | Rôle |
|---|---|
| `$HOME` | Espace par défaut à la connexion. Relativement petit (quelques Go), mais **sauvegardé**. |
| `$WORK` | Espace plus conséquent (souvent quelques To) pour installer les codes et les bibliothèques et stocker de gros fichiers. |
| `$SCRATCH` | Espace de travail des simulations, très rapide en lecture et en écriture, mais **non sauvegardé**. |
| `$STORE` | Sauvegarde de gros volumes de données à long terme ; l'accès est réservé aux gros fichiers. |

!!! info "Sur votre calculateur"

    Tous les calculateurs ne proposent pas ces quatre espaces, et leurs
    noms peuvent varier (`$WORKDIR` au lieu de `$WORK`, par exemple) :
    vérifiez dans sa documentation.
