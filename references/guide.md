# Première revue en lecture seule

Depuis le dossier du skill, lancer avec Python 3.9 ou ultérieur, sans dépendance externe.

```sh
python3 scripts/control.py assets/attendus.csv assets/envoyes.csv assets/confirmes.csv
```

Deux personnes sont attendues et deux dossiers envoyés. A01 apparaît partout. Pour B02 au Sud, la transmission et la confirmation restent à vérifier. C03 figure dans les envois hors population prévue. Vérifier si un remplacement a été validé avant toute relance. Le code de sortie 1 est voulu pour cette démonstration.

## Adapter des exports provenant de votre outil RH

Travailler sur des copies privées. Si les colonnes diffèrent, établir la correspondance avec le propriétaire des données. Préparer trois CSV UTF-8 séparés par des virgules avec le même en-tête exact.

| Champ | Valeur |
| --- | --- |
| id | Identifiant stable pseudonymisé, zéros initiaux conservés |
| site | Code commun à toutes les sources |
| periode | Même période exacte dans les trois fichiers, par exemple 2030-01-03/2030-01-15 |
| demarche | Une opération par ligne, par exemple entree ou paie |

Utiliser les affectations validées pour les attendus, le contenu des lots réellement expédiés pour les envois et les preuves d’acceptation vérifiées pour les confirmations. Si une preuve couvre plusieurs sites, vérifier sa portée avant de créer chaque ligne. Ne jamais inventer un identifiant. Isoler les cas ambigus. Si une source est inaccessible, déclarer la revue partielle. Un fichier avec en-tête seul signifie que la source a été consultée et ne contient aucune ligne.

Le script compare les clés exactes après suppression des espaces extérieurs. Il ne consulte aucun service. Vérifier séparément les dates qui se chevauchent, les heures et la validité des pièces. Code 0 pour des clés concordantes, 1 pour des écarts, 2 pour des données illisibles ou une population attendue vide.

## Exemple d’alerte privée

« Sud · B02 commence demain à 9 h. Je ne retrouve pas sa confirmation dans le relevé. La coordination RH doit vérifier le dernier lot avant 16 h aujourd’hui. Si C03 est le remplaçant confirmé, corriger la liste attendue et refaire le contrôle. Sinon, solliciter le responsable du site pour sécuriser le service. »
