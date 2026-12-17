# Zuli HR • Édition publique 1.0.1

**Deux dossiers attendus, deux dossiers envoyés. Et pourtant une personne manque.** Zuli compare chaque personne, site, période et démarche pour identifier les écarts et préparer la prochaine action.

[Lire les instructions](SKILL.md) · [Essayer la démonstration](references/guide.md) · [Modèle de suivi](assets/suivi.csv)

## Télécharger et essayer

1. Sur GitHub, choisir **Code → Download ZIP**. Décompresser et renommer le dossier contenant SKILL.md en `zuli-hr-public`.
2. Dans un agent compatible avec les Agent Skills, ajouter ce dossier à son répertoire de skills. Pour un essai manuel, fournir SKILL.md et les trois CSV fictifs à votre assistant.
3. Essayer cette demande.

> Utilise Zuli HR sur les trois fichiers d’exemple. Qui manque dans le lot et qui y figure en trop ? Propose un contrôle avant le prochain service. Ne contacte personne.

Le résultat doit signaler B02 et C03. Le [guide](references/guide.md) explique comment reproduire le contrôle hors ligne et adapter vos propres exports CSV. Les tests se lancent avec `python3 -B scripts/test_control.py`.

## Usage en équipe

Définir en privé les sites, sources, responsables, échéances et délégations. Conserver les données de travail hors du dépôt. Le téléchargement ne donne aucun accès à vos applications. Les rappels nécessitent un planificateur autorisé. L’équipe reste responsable des décisions et de la vérification des règles locales.

Projet indépendant. Aucun compte de démonstration ni secret requis.
