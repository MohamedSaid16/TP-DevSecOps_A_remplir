# Rapport - Infrastructure as Code et DevSecOps

**Universite :** Ibn Khaldoun de Tiaret  
**Departement :** Mathematiques et Informatique  
**Formation / module :** Master 1 Securite Informatique - DevOps  
**Etudiant(e) :** A completer  
**Enseignant :** Abdelkader Ouared  
**Projet :** Stockage local MinIO avec Terraform, Docker et Python

## 1. Architecture

Docker Compose demarre MinIO et conserve les donnees dans le volume nomme `minio_data`. L'API S3 (port 9000) et la console MinIO (port 9001) sont exposees uniquement sur la boucle locale. Terraform utilise le fournisseur AWS avec un endpoint S3 local pour creer le bucket `university-documents` et activer la gestion des versions. Les scripts Python utilisent boto3 et les variables locales du fichier `.env` pour deposer, telecharger et supprimer les versions des objets.

Le fichier `.env` et l'etat Terraform restent locaux. Le workflow GitHub Actions execute les tests unitaires, Bandit sur Python et Checkov sur Terraform lors des pushs vers `main` et des pull requests.

## 2. Deploiement

1. Installer Docker Desktop, Terraform 1.5+, Python et Git.
2. Copier `.env.example` en `.env`, remplacer les valeurs d'exemple par des secrets uniques, puis demarrer MinIO avec `docker compose up -d`.
3. Dans PowerShell, charger les deux identifiants depuis `.env` dans `TF_VAR_access_key` et `TF_VAR_secret_key`.
4. Executer `terraform -chdir=terraform init`, `validate`, `plan`, puis examiner le plan avant `apply`.
5. Installer les dependances avec `python -m pip install -r python/requirements.txt`.
6. Executer `python python/upload.py` puis `python python/download.py`; verifier le fichier telecharge dans `python/rapport_recupere.pdf`.
7. Lancer les tests unitaires, Bandit et Checkov localement et examiner tous les resultats.
8. Verifier l'execution du workflow dans l'onglet Actions du depot et inserer une capture d'ecran reelle avant la remise.

## 3. Tests et analyses

- **Tests unitaires Python :** deux tests couvrent le refus de credentials manquants et la configuration du client S3 en mode path-style. Resultat local : a renseigner apres execution de `python -m unittest discover -s python -p "test_*.py"`.
- **Bandit :** resultat local : a renseigner apres execution de `bandit -r python/`.
- **Checkov :** resultat local : a renseigner apres execution de `checkov -d terraform/`. Les controles AWS doivent etre interpretes en tenant compte du fait que la cible est un MinIO local, pas AWS.
- **Transfert MinIO de bout en bout :** a executer avec Docker Desktop demarre et un `.env` local configure.
- **GitHub Actions :** capture d'ecran du resultat a inserer apres une execution reussie; aucune capture n'est simulee dans ce rapport.

## 4. Risques et mesures

| Risque | Mesure appliquee ou recommandee |
|---|---|
| Fuite des mots de passe | `.env` est ignore par Git; le depot ne contient qu'un fichier d'exemple avec des placeholders. |
| Exposition reseau du service local | Les ports API et console sont lies a `127.0.0.1`. |
| Perte de donnees | MinIO conserve ses donnees dans un volume Docker nomme; `down -v` est reserve a une suppression volontaire. |
| Suppression incomplete d'un bucket versionne | Le script de nettoyage parcourt les pages, versions et marqueurs de suppression avant `terraform destroy`. |
| Fuite via l'etat Terraform | Etat, plans et variables Terraform sont ignores par Git; `.gitignore` n'est pas du chiffrement. Utiliser un backend distant chiffre et controle d'acces en production. |
| Configuration S3 insuffisamment protegee | Examiner les resultats Checkov. Pour un vrai cloud, ajouter chiffrement, blocage d'acces public, journalisation, politiques minimales et gestion des cles adaptee. |
| Identifiants trop privilegies | Le TP utilise le compte administrateur local MinIO; en production, creer un utilisateur dedie avec les seuls droits necessaires et faire une rotation des secrets. |
| Transport non chiffre | HTTP n'est utilise que pour la boucle locale du TP; deployer TLS et une gestion de certificats dans un environnement partage ou de production. |

## 5. Questions de comprehension

1. **DevOps et DevSecOps :** DevOps rapproche developpement et exploitation pour livrer et exploiter plus efficacement. DevSecOps integre en plus les controles de securite a chaque etape du cycle de vie.
2. **Role de Terraform :** declarer et gerer de maniere reproductible le bucket S3 compatible et son versioning.
3. **Docker et Terraform :** Docker execute et isole les services dans des conteneurs; Terraform decrit et gere l'infrastructure par du code.
4. **MinIO :** il fournit une API compatible S3 en local, sans cout de service cloud, pour les exercices et les tests.
5. **`terraform plan` et `terraform apply` :** `plan` previsualise les changements; `apply` les execute apres validation.
6. **Docker Compose :** declarer les conteneurs, ports, variables, commandes, volumes et leur cycle de vie.
7. **Mots de passe dans le code :** ils seraient exposes dans l'historique Git, les copies du depot et les journaux; il faut les fournir via un gestionnaire de secrets ou l'environnement.
8. **Checkov :** analyser les configurations IaC et signaler des controles de securite potentiellement manquants.
9. **Checkov et Bandit :** Checkov analyse l'infrastructure declarative; Bandit recherche des problemes de securite dans le code Python.
10. **Docker local et GitHub Actions :** Docker heberge MinIO sur la machine de developpement; Actions execute les controles du depot sur un runner distant.
11. **Verification avant deploiement :** elle permet de detecter les erreurs et expositions avant qu'elles n'affectent des donnees ou des services.
12. **Adaptation au cloud :** remplacer MinIO par un service objet gere, utiliser identites et permissions a privilege minimal, TLS, chiffrement et backend Terraform distant protege, puis adapter et valider les controles IaC.

## 6. Conclusion

Le projet automatise le cycle local de stockage de documents et integre des controles de securite reproductibles. Les resultats locaux des analyses et le resultat GitHub Actions doivent etre ajoutes apres execution effective; ce rapport ne presente pas de controles non executes comme des resultats positifs.
