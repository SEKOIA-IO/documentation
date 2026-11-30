# Migration docs.sekoia.com : MkDocs Material -> GitBook

## Contexte

- Source actuelle : MkDocs Material (`mkdocs.yml`, nav, plugin mkdocs-redirects, inclusions
  `{!_shared_content/...!}`, liens symboliques vers `_shared_content`).
- `main` continue d'alimenter le site MkDocs en production jusqu'à la bascule.
- L'équipe Intégrations travaille sur `gitbook-migration-tooling`, périmètre `docs/integration/`.
  Ne JAMAIS modifier `docs/integration/` ni `_shared_content/integration/` sans me le demander.
- Branche `gitbook` : connectée à GitBook via Git Sync. La structure (renommages, ordre des pages,
  SUMMARY.md) se pilote DEPUIS GITBOOK. Exemple prévu : `xdr` renommé en `defend`.

## Règles impératives

- Toujours `git pull` la branche `gitbook` avant d'agir : GitBook y pousse ses propres commits.
- Ne jamais déplacer ni renommer de fichier en local sur `gitbook` : on le fait dans GitBook.
- Ne jamais convertir la syntaxe à la main : `scripts/convert_mkdocs.py`.
- Ne pas modifier le contenu situé entre `<!-- include:... -->` et `<!-- endinclude:... -->` :
  il est régénéré depuis `_shared_content` à chaque synchronisation.
- Toujours lancer sans `--write` d'abord, me montrer le résultat, attendre ma validation.

## Commandes

- Première conversion (une seule fois) : `scripts/prepare_gitbook_branch.sh`
- Synchro régulière : `scripts/sync_from_branch.sh main` puis `scripts/sync_from_branch.sh gitbook-migration-tooling`
  (pas de `git merge` : les modifications sont converties puis appliquées par `scripts/port_changes.py`).
  En cas de conflit (code 2) : résoudre les marqueurs `<<<<<<<`, puis `FINISH=1 scripts/sync_from_branch.sh <source>`.
  Ne JAMAIS relancer la synchro normale avant d'avoir fait le FINISH.

En cas de conflit lors d'une synchro : m'expliquer chaque conflit fichier par fichier et proposer
une résolution. Règle par défaut : structure et emplacement = version `gitbook` ; texte = version source.

## Étapes de la bascule

### Avant le gel

- Toutes les PR ouvertes sur `main` sont fusionnées ou fermées.
- Le contenu Intégrations est fusionné dans `gitbook` (pages converties, `action_library`, SUMMARY.md)
  et leurs générateurs pointent vers `gitbook`.
- L'équivalent GitBook des redirections par UUID (`plugins/integration_by_uuid.py`) est prêt.

### Au gel (aucune fusion sur `main` à partir de là)

1. `git fetch` puis poser le tag `mkdocs-final` sur `origin/main` et le pousser :
   `git fetch origin && git tag mkdocs-final origin/main && git push origin mkdocs-final`.
2. Dernière synchro : `scripts/sync_from_branch.sh main`, puis les générateurs Intégrations.
3. `python3 scripts/check_links.py` : zéro partout.
4. `python3 scripts/export_redirects.py`, puis import de `migration/redirects.csv` dans les redirections
   de site GitBook (avec les redirections propres à Intégrations).
5. `python3 scripts/check_urls.py --sitemap https://docs.sekoia.com/sitemap.xml --new-base <URL du site GitBook> --extra migration/redirects.csv` :
   zéro échec.

### Jour J

6. Désactiver le workflow de déploiement MkDocs sur `main` (GitHub > Actions > Disable workflow),
   puis le workflow de synchro `main` → `gitbook`.
7. Faire pointer docs.sekoia.com vers le site GitBook (domaine personnalisé).
8. `git checkout gitbook && git merge -s ours main`, puis amener `main` sur `gitbook`
   (`git checkout main && git merge --ff-only gitbook`, ou PR `gitbook` → `main`) et pousser.
9. Vérifier qu'aucune demande de modification n'est ouverte dans GitBook, puis reconnecter chaque
   espace à la branche `main`.
10. Relancer `check_urls.py` avec `--new-base https://docs.sekoia.com`.

### Après la bascule

- Reporter les PR retardataires avec `scripts/port_changes.py`, puis ouvrir une nouvelle PR.
- Supprimer ce qui ne sert plus : `_shared_content/` (sauf ce qu'utilisent encore les générateurs
  Intégrations), `docs/assets/`, `plugins/`, `lib/openapi-viewer/` et `mise.toml` (avec l'équipe API),
  puis archiver `migration/` et les scripts de migration.
- Réécrire `README.md` en guide de contribution GitBook.
- Supprimer la branche `gitbook` une fois les espaces reconnectés à `main`.

## Contenus générés (ne jamais éditer dans GitBook ni à la main)

- `docs/integration/` (intakes, depuis SEKOIA-IO/intake-formats)
- Connecteurs d'actifs (depuis SEKOIA-IO/automation-module)
- `integration/action_library/` (bibliothèque de playbooks, ~100 pages : vit dans Integrations,
  la copie de Defend a été supprimée au découpage et ses URL redirigées)
- Le bloc inclus dans `built_in_detection_rules.md` (règles de détection)
Toute modification de ces pages doit passer par les générateurs de l'équipe Intégrations.

## Syntaxe GitBook produite

- `!!!` -> `{% hint style="info|success|warning|danger" %}` ... `{% endhint %}`
- `???` -> `<details><summary>...</summary>` ... `</details>`
- `===` -> `{% tabs %}{% tab title="..." %}` ... `{% endtab %}{% endtabs %}`
- Liens internes : relatifs, vers le fichier `.md`.
