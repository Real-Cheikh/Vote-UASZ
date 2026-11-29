# RÉPUBLIQUE DU SÉNÉGAL
**Un Peuple — Un But — Une Foi**

## UNIVERSITÉ ASSANE SECK DE ZIGUINCHOR (UASZ)
### UFR Sciences et Technologies • Département d'Informatique
**Licence 3 Informatique (L3 2I) — Année Académique 2025/2026**

---

# RAPPORT TECHNIQUE DES PROJETS ET LIVRABLES

# Vote UASZ : Plateforme Officielle de Vote Électronique Universitaire Sécurisé
*Architecture Cloud Hybride, Sécurité Cryptographique HMAC/Argon2id, Isoloir Numérique Anonymisé et Certification PDF des Résultats*

---

### Informations Générales du Projet

| Paramètre | Valeur Officielle |
|---|---|
| **Identifiant du Projet** | **Projet P3 — Vote UASZ** |
| **Intitulé Officiel** | **Vote UASZ — Plateforme de vote électronique sécurisée** |
| **Université & UFR** | **Université Assane Seck de Ziguinchor (UASZ)** • UFR Sciences et Technologies |
| **Département & Formation** | **Département d'Informatique** • Licence 3 Informatique (L3 2I) |
| **Enseignant Responsable** | **M. Khalifa Gaye** |
| **Membres du Groupe (5 étudiants)** | **1. Cheikh Abdou Mbacke NDAO** *(Lead Architecture & Référent Git)*<br/>**2. Aida Fall MBENGUE** *(Conception IHM & Ergonomie Responsive)*<br/>**3. Pape Malick BADJI** *(Dépouillement & Temps Réel)*<br/>**4. Banel Sall DIONE** *(Candidatures, Collèges & Recours)*<br/>**5. Maimouna BADJI** *(Qualité, Tests & Documentation)* |
| **Date limite de remise** | **Lundi 30 Novembre 2026** *(Remise du dossier sous format numérique)* |
| **Dépôt Git Source** | [GitHub : Real-Cheikh/Vote-UASZ](https://github.com/Real-Cheikh/Vote-UASZ) *(branches `main`, `develop`)* |
| **Application Web (Frontend)** | [Vercel : https://vote-uasz-ojy5.vercel.app](https://vote-uasz-ojy5.vercel.app) |
| **Backend API REST** | [Railway : https://vote-uasz-production.up.railway.app/api/v1](https://vote-uasz-production.up.railway.app/api/v1) |
| **Documentation Swagger UI** | [Swagger : https://vote-uasz-production.up.railway.app/swagger-ui.html](https://vote-uasz-production.up.railway.app/swagger-ui.html) |

---

> [!NOTE]
> **RÉSUMÉ EXÉCUTIF :** Ce rapport technique constitue le livrable académique officiel d'évaluation de l'application **Vote UASZ** pour le niveau Licence 3 Informatique. Il couvre l'intégralité du cycle de vie du projet : analyse des besoins, modélisation UML (Cas d'utilisation, Classes, Séquences de vote/auth/candidature, Architecture 3-tiers), choix d'implémentation industrielle (Angular 21 zoneless, Spring Boot 3 Java 21, PostgreSQL Supabase), matrice de sécurité cryptographique (Argon2id, HMAC-SHA256 serveur, isolation transactionnelle, anonymat de l'urne à double barrière), validation par **79 tests automatisés** (56 tests d'intégration backend + 23 tests unitaires Vitest, 0 échec), couverture de code officielle **JaCoCo de 66.47 % des lignes (&ge; 60 % exigé)** et **65.15 % des instructions**, déploiement infonuagique avec validation responsive sur smartphone réel, et auto-évaluation rigoureuse selon les critères du brief enseignant.

---

## TABLE DES MATIÈRES

1. [1. Introduction](#1-introduction)
   - [1.1 Problématique Métier Universitaire](#11-problématique-métier-universitaire)
   - [1.2 Objectifs Stratégiques du Projet Vote UASZ](#12-objectifs-stratégiques-du-projet-vote-uasz)
2. [2. Analyse des besoins](#2-analyse-des-besoins)
   - [2.1 Acteurs et Matrice des Rôles](#21-acteurs-et-matrice-des-rôles)
   - [2.2 Diagramme de Cas d'Utilisation UML](#22-diagramme-de-cas-dutilisation-uml)
   - [2.3 Tableau des Fonctionnalités du Cahier des Charges Minimal](#23-tableau-des-fonctionnalités-du-cahier-des-charges-minimal)
3. [3. Conception](#3-conception)
   - [3.1 Modèle Relationnel de Données et Diagramme de Classes UML](#31-modèle-relationnel-de-données-et-diagramme-de-classes-uml)
   - [3.2 Diagrammes de Séquence des Workflows Clés](#32-diagrammes-de-séquence-des-workflows-clés)
   - [3.3 Workflow de Vote Anonyme à Double Barrière](#33-workflow-de-vote-anonyme-à-double-barrière)
   - [3.4 Architecture Technique Globale 3-Tiers et Services Externes](#34-architecture-technique-globale-3-tiers-et-services-externes)
4. [4. Réalisation](#4-réalisation)
   - [4.1 Choix Technologiques Justifiés](#41-choix-technologiques-justifiés)
   - [4.2 Sécurité : Authentification JWT, Mots de Passe, Cryptographie et Modèle d'Anonymat Électoral](#42-sécurité--authentification-jwt-mots-de-passe-cryptographie-et-modèle-danonymat-électoral)
   - [4.3 Captures d'Écran Commentées du Système en Production](#43-captures-décran-commentées-du-système-en-production)
   - [4.4 Dépouillement en Direct et Version Mobile Responsive Réelle (360–375 px)](#44-dépouillement-en-direct-et-version-mobile-responsive-réelle-360375-px)
5. [5. Tests et qualité](#5-tests-et-qualité)
   - [5.1 Stratégie de Tests et Approche Qualité](#51-stratégie-de-tests-et-approche-qualité)
   - [5.2 Synthèse des Résultats d'Exécution Automatisée (79 Tests Réussis)](#52-synthèse-des-résultats-dexécution-automatisée-79-tests-réussis)
   - [5.3 Rapport Officiel de Couverture JaCoCo (Exigence >= 60% Validée à 66.5%)](#53-rapport-officiel-de-couverture-jacoco-exigence--60-validée-à-665)
6. [6. Déploiement](#6-déploiement)
   - [6.1 Plateformes et Environnements d'Hébergement en Production](#61-plateformes-et-environnements-dhébergement-en-production)
   - [6.2 Variables d'Environnement Clés (Configuration Sécurisée)](#62-variables-denvironnement-clés-configuration-sécurisée)
   - [6.3 Limites Rencontrées avec l'Hébergement Gratuit et Solutions Apportées](#63-limites-rencontrées-avec-lhébergement-gratuit-et-solutions-apportées)
7. [7. Bilan](#7-bilan)
   - [7.1 Auto-Évaluation selon les Critères de Réussite du Brief](#71-auto-évaluation-selon-les-critères-de-réussite-du-brief)
   - [7.2 Difficultés Rencontrées et Solutions Apportées](#72-difficultés-rencontrées-et-solutions-apportées)
   - [7.3 Perspectives d'Amélioration](#73-perspectives-damélioration)
8. [Annexes](#annexes)
   - [Annexe 1 : Tableau Officiel de Répartition des Tâches par Membre du Groupe](#annexe-1--tableau-officiel-de-répartition-des-tâches-par-membre-du-groupe)
   - [Annexe 2 : Extrait de la Documentation des Endpoints d'API (Swagger / OpenAPI)](#annexe-2--extrait-de-la-documentation-des-endpoints-dapi-swagger--openapi)
   - [Annexe 3 : Guide d'Utilisation et Comptes pour l'Évaluation](#annexe-3--guide-dutilisation-et-comptes-pour-lévaluation)

---

# 1. INTRODUCTION

### 1.1 Problématique Métier Universitaire
Au sein des universités publiques sénégalaises, et particulièrement à l'**Université Assane Seck de Ziguinchor (UASZ)**, l'organisation régulière des élections académiques représente un exercice démocratique capital mais logistiquement complexe. Ces scrutins concernent l'élection des délégués étudiants d'UFR, des représentants de départements et de promotions, ainsi que des représentants du Personnel d'Enseignement et de Recherche (PER) et du Personnel Administratif, Technique et de Service (PATS).

Traditionnellement menés sous forme de votes physiques à bulletins papier et urnes transparentes, ces processus se heurtent à des écueils majeurs :
- **Lourdeurs et coûts logistiques :** Impression massive de bulletins, acheminement vers les différents campus et immobilisation de salles d'examen.
- **Risques de contestations et d'irrégularités :** Suspicions de bourrage d'urne, contestations physiques lors du dépouillement nocturne et risques de double émargement manuel.
- **Taux d'abstention élevé :** Les étudiants en stage, les apprenants résidant hors du campus ou les personnels en déplacement académique ne peuvent exprimer leur suffrage.
- **Délais d'attente des résultats :** Centralisation lente des procès-verbaux papier et dépouillements manuels sujets aux erreurs humaines.

### 1.2 Objectifs Stratégiques du Projet Vote UASZ
Conformément au brief du projet L3 2I, la plateforme **Vote UASZ** a été conçue pour offrir un environnement logiciel souverain, transparent, auditable et inviolable répondant aux exigences fondamentales de l'ingénierie électorale moderne :
1. **Sincérité et Intégrité Électorale :** Impossibilité algorithmique de bourrage d'urne et unicité stricte du vote (anti-double vote atomique).
2. **Secret Absolu du Suffrage (Anonymat) :** Découplage architectural irréversible entre l'identité civile de l'électeur et son bulletin scellé dans l'urne.
3. **Authentification Forte et Contrôle d'Éligibilité :** Restriction stricte aux domaines académiques officiels (`@zig.univ.sn` et `@uasz.sn`), hachage Argon2id et défi OTP temporaire (5 minutes).
4. **Vérifiabilité Individuelle :** Délivrance immédiate d'un récépissé numérique comportant une empreinte cryptographique SHA-256 permettant à chaque votant d'attester l'inclusion de son bulletin.
5. **Transparence et Diffusion en Temps Réel :** Dépouillement automatisé avec diffusion instantanée via WebSocket STOMP et publication d'un Procès-Verbal officiel certifié en PDF scellé par empreinte.
6. **Traçabilité et Auditabilité Immuable :** Grand livre d'audit chaîné par hachage cryptographique (Hash-chaining SHA-256) enregistrant tout événement d'administration.

---

# 2. ANALYSE DES BESOINS

### 2.1 Acteurs et Matrice des Rôles

| Acteur / Rôle | Description & Périmètre Fonctionnel | Privilèges Spécifiques |
|---|---|---|
| **Électeur UASZ**<br/>`ROLE_ELECTEUR` | Étudiant, enseignant ou personnel inscrit sur une liste électorale universitaire. | • Consultation des scrutins ouverts<br/>• Demande de code OTP (5 min)<br/>• Émission d'un vote anonyme sous isoloir<br/>• Récépissé SHA-256 & Dépôt de recours |
| **Candidat**<br/>`ROLE_CANDIDAT` | Électeur ayant postulé à une élection ouverte avec pièces justificatives obligatoires. | • Dépôt dossier candidature (PDF)<br/>• Suivi de l'instruction collégiale<br/>• Publication de contenus de campagne (profession de foi, biographie) |
| **Commission Électorale**<br/>`ROLE_COMMISSION_ELECTORALE` | Organe collégial indépendant supervisant le bon déroulement des élections. | • Paramétrage des scrutins & collèges<br/>• Validation/rejet des candidatures<br/>• Clôture & Dépouillement automatisé<br/>• Publication & Génération PV PDF certifié<br/>• Instruction des recours contentieux |
| **Super Administrateur**<br/>`ROLE_SUPER_ADMIN_ELECTORAL` | Administrateur système et institutionnel garant du socle technique. | • Gestion des comptes institutionnels<br/>• Création commissaires électoraux<br/>• Archivage des scrutins clôturés<br/>• Supervision des journaux d'audit chaînés |

### 2.2 Diagramme de Cas d'Utilisation UML

![Diagramme de Cas d'Utilisation UML](docs/uml/use_case_diagram.png)
*Figure 1 : Diagramme de Cas d'Utilisation UML global de la plateforme Vote UASZ.*

### 2.3 Tableau des Fonctionnalités du Cahier des Charges Minimal

| Fonctionnalité Attendue | Statut Réel | Détails d'Implémentation & Preuves Techniques |
|---|---|---|
| **Authentification Forte & JWT** | **Réalisée** | Filtre JWT Bearer (TTL 15 min), Refresh Token (24h). Mots de passe chiffrés en **Argon2id**. Restriction aux domaines institutionnels `@zig.univ.sn` et `@uasz.sn`. |
| **Gestion des Collèges & Éligibilité** | **Réalisée** | Configuration multicritère (UFR, département, niveau d'études, catégorie PER/PATS/Étudiant). Vérification automatique côté serveur via `EligibilityService`. |
| **Dépôt & Validation Candidatures** | **Réalisée** | Téléversement sécurisé multipart (PDF casier judiciaire, carte d'étudiant, profession de foi). Workflow d'instruction collégiale par la commission avec motifs de rejet. |
| **Isoloir Numérique & Vote Anonyme** | **Réalisée** | Protocole à double barrière : validation OTP HMAC, émargement atomique `a_vote=true`, jeton éphémère `VoteCredential` et dépôt d'un bulletin sans `user_id`. |
| **Dépouillement & Direct WebSocket** | **Réalisée** | Calcul automatisé des suffrages, blancs et taux de participation. Diffusion instantanée en streaming WebSocket STOMP (canal `/topic/results/{id}`) avec graphiques Chart.js. |
| **Certification PDF des Procès-Verbaux** | **Réalisée** | Génération dynamique d'un PV officiel sous OpenPDF avec tableau des scores, signatures numériques de la commission et empreinte de scellement cryptographique SHA-256. |
| **Journal d'Audit Immuable** | **Réalisée** | Registre d'événements chaîné par hachage cryptographique (Hash-chaining SHA-256 type mini-blockchain). Détection immédiate de toute altération malveillante en base. |
| **Gestion des Recours & Contentieux** | **Réalisée** | Module dédié permettant aux électeurs de formuler une réclamation motivée avec pièces jointes. Traitement et publication des décisions par la Commission Électorale. |
| **Passerelle SMS Nationale (Orange/Free)** | **Partielle** | L'architecture supporte l'envoi d'OTP par e-mail SMTP officiel. La passerelle SMS directe par API d'opérateur télécom local est modélisée mais nécessite un abonnement commercial actif. |
| **Paiement Caution Candidature (Wave)** | **Non requise / Option** | Les élections universitaires UASZ étant légalement gratuites selon le règlement intérieur académique, l'intégration du paiement Wave Sandbox a été réservée pour extension future. |

---

# 3. CONCEPTION

### 3.1 Modèle Relationnel de Données et Diagramme de Classes UML
La conception de la base de données PostgreSQL repose sur 12 entités maîtresses orchestrées par des règles d'intégrité strictes. L'innovation architecturale majeure réside dans le **découplage cryptographique total de l'urne électronique** :

![Diagramme de Classes UML](docs/uml/class_diagram.png)
*Figure 2 : Diagramme de Classes UML et Modèle Relationnel de données de Vote UASZ.*

#### Principes d'Intégrité et Règle d'Or de l'Urne Électronique
- **Absence totale de clé étrangère `user_id` dans `ballots` :** Contrairement aux applications CRUD ordinaires, la table `ballots` (l'urne) ne contient aucune colonne permettant de relier un bulletin à l'électeur l'ayant émis. Seul un identifiant d'élection, le candidat sélectionné (ou NULL en cas de vote blanc) et l'empreinte de contrôle SHA-256 y figurent.
- **Table `eligibility_records` (Table d'émargement) :** Elle enregistre si l'électeur a accompli son devoir civique (`a_vote = true`). L'opération de mise à jour d'émargement et la génération du jeton anonyme sont exécutées dans une transaction isolée hermétiquement de l'opération d'insertion du bulletin.
- **Table `audit_events` (Journal chaîné) :** Chaque enregistrement calcule :
  $$\text{empreinte\_chaine} = \text{SHA256}(\text{id} + \text{date} + \text{type} + \text{acteur} + \text{resultat} + \text{empreinte\_precedente})$$
  ce qui interdit toute suppression ou modification rétroactive par un administrateur malveillant.

### 3.2 Diagrammes de Séquence des Workflows Clés

#### Workflow 1 : Inscription, Contrôle de Domaine et Authentification Forte JWT
Ce workflow illustre le filtre d'admission à la plateforme. Tout compte créé est validé vis-à-vis des domaines institutionnels UASZ, le mot de passe subit un salage cryptographique et un hachage en mémoire **Argon2id**, et la session est sécurisée par jeton JWT signé HMAC-SHA256 :

![Diagramme de Séquence Inscription et Authentification](docs/uml/sequence_auth.png)
*Figure 3 : Diagramme de séquence UML — Inscription académique et Authentification JWT / Argon2id.*

#### Workflow 2 : Dépôt, Instruction et Validation de Candidature
Ce workflow garantit l'équité des candidatures. Le candidat transmet ses pièces administratives sous format multipart/form-data. La Commission Électorale examine les pièces de manière collégiale et publie sa décision motivée avec journalisation immédiate :

![Diagramme de Séquence Candidature](docs/uml/sequence_candidacy.png)
*Figure 4 : Diagramme de séquence UML — Dépôt de dossier et instruction par la Commission Électorale.*

### 3.3 Workflow de Vote Anonyme à Double Barrière (Workflow 3)
Il s'agit du cœur névralgique de Vote UASZ. Le protocole résout simultanément le défi de l'anti-double vote et celui du secret absolu :

![Diagramme de Séquence Vote Anonyme](docs/uml/sequence_vote.png)
*Figure 5 : Diagramme de séquence UML — Protocole de Vote Anonyme à Double Barrière OTP/Urne.*

### 3.4 Architecture Technique Globale 3-Tiers et Services Externes
L'application est déployée selon une architecture distribuée résiliente et hautement disponible reliant le frontend web, le backend conteneurisé et le SGBD hébergé :

![Architecture Technique Globale](docs/uml/architecture_diagram.png)
*Figure 6 : Architecture Technique Globale (Vercel Edge, Spring Boot Railway, Supabase PostgreSQL, STOMP).*

---

# 4. RÉALISATION

### 4.1 Choix Technologiques Justifiés

| Composant / Couche | Technologie Retenue | Justification Technique & Bénéfices Opérationnels |
|---|---|---|
| **Frontend SPA** | **Angular 21.2.0**<br/>(Standalone & Signals) | Architecture réactive de pointe, élimination des dégradations de performance ZoneJS grâce aux Signals, typage statique TypeScript strict et protection native contre les failles XSS. |
| **Backend API REST** | **Spring Boot 3.3.5**<br/>(Java 21 LTS) | Écosystème de sécurité Spring Security 6 robuste, Virtual Threads de Java 21 pour gérer la charge concurrente lors des pointes de vote, et conformité standard Jakarta EE. |
| **SGBD Relationnel** | **PostgreSQL 16**<br/>(Hébergé Supabase) | Conformité ACID absolue indispensable pour les transactions de vote, contraintes d'unicité strictes évitant les accès concurrents, et connexions sécurisées par SSL obligatoire. |
| **Gestion Schéma** | **Flyway 10.15.2** | Migrations versionnées et immuables assurant la reproductibilité exacte de la base entre environnements de développement, de test CI et de production. |
| **Temps Réel** | **WebSocket STOMP**<br/>(@stomp/stompjs) | Communication bidirectionnelle légère permettant de pousser les mises à jour des scores et le taux de participation sans polling HTTP agressif. |
| **Certification PDF** | **OpenPDF 2.0.3**<br/>(Fork libre iText) | Moteur d'édition de documents vectoriels fiable, libre de droits commerciaux, permettant d'apposer des métadonnées cryptographiques de scellement. |

### 4.2 Sécurité : Authentification JWT, Mots de Passe, Cryptographie et Modèle d'Anonymat Électoral
La sécurité de Vote UASZ a été auditée et durcie pour atteindre un niveau de garantie institutionnel :
- **Argon2id pour les Mots de Passe :** Vainqueur de la *Password Hashing Competition*, l'algorithme **Argon2id** (implémenté via le provider Bouncy Castle dans `PasswordConfig.java` avec `Argon2PasswordEncoder.defaultsForSpringSecurity_v5_8()`) est paramétré de manière optimale :
  - Mémoire de travail : `16 384 KiB (16 MiB)`
  - Itérations temporelles : `2`
  - Parallélisme (threads) : `1`
  - Longueur du sel cryptographique : `16 octets` générés par `SecureRandom`
  - Longueur de l'empreinte hachée : `32 octets`
  Cette configuration offre une résistance maximale contre les attaques matérielles sur GPU et circuits dédiés (ASIC), tout en garantissant des performances adaptées aux conteneurs de production.
- **Salage et Hachage des Codes OTP Exclusivement Côté Serveur :** Les codes OTP temporaires de 6 chiffres ne sont **jamais stockés en clair**. Ils sont hachés au moyen de **HMAC-SHA256** en utilisant une clé secrète serveur (`app.otp.hmac-secret`), injectée via les variables d'environnement de production. **La clé HMAC n'est jamais présente dans la base PostgreSQL Supabase**, où seule l'empreinte hachée (`code_hache`) et le sel sont enregistrés. La durée de validité est fixée à 5 minutes (300 s), les tentatives sont limitées à 3, et l'isolation transactionnelle `REQUIRES_NEW` garantit l'incrémentation immédiate du compteur d'échecs même en cas de rollback global.
- **Analyse Approfondie de l'Anonymat du Vote (Garanties Structurelles et Modèle de Menace) :**
  - *Garanties structurelles démontrées :* L'urne électronique (`ballots`) ne comporte **aucune clé étrangère ni colonne `user_id`**. Le processus repose sur un jeton anonyme éphémère (`VoteCredential`) valide 15 minutes, découplant l'émargement (`eligibility_records.a_vote = true`) du dépôt effectif du suffrage.
  - *Limites techniques et menaces résiduelles :* Bien que la structure relationnelle garantisse l'absence de lien direct en base, une analyse de sécurité approfondie met en évidence des risques d'inférence indirecte :
    1. **Attaque par corrélation temporelle (*timing attack*) :** Dans un scrutin à très faible affluence ou en heures creuses, un auditeur observant l'horodatage d'émargement `eligibility_records.date_vote` et l'horodatage de dépôt `ballots.date_enregistrement` pourrait tenter une corrélation statistique si l'écart est très faible.
    2. **Corrélation par les journaux réseau (*reverse-proxy logs*) :** Les logs d'accès HTTP de l'infrastructure d'hébergement enregistrent l'adresse IP et le `User-Agent` de la requête d'émargement et de celle de vote.
    3. **Corrélation par séquence d'insertion :** L'ordre séquentiel d'attribution des identifiants auto-incrémentés dans les deux tables pourrait permettre des déductions d'ordre d'arrivée.
  - *Atténuations recommandées pour un scrutin généralisé :* Pour une élection universitaire à grande échelle, le système préconise la mise en place d'un mécanisme de mélange cryptographique asynchrone (*shuffling buffer* / *mixnet*), la purge automatique des journaux IP du reverse-proxy lors du vote, et l'ordonnancement aléatoire des bulletins avant dépouillement.
- **Protection des Canaux de Communication :** Tous les échanges transitent exclusivement par HTTPS avec chiffrement TLS 1.3 et WSS pour les WebSockets. Les en-têtes HTTP de sécurité (CSP, HSTS, X-Content-Type-Options) sont strictement appliqués par Spring Security.
- **Neutralisation Définitive des Comptes Démo en Production :** Le système a été totalement épuré des accès de test. Les comptes orphelins ont été purgés et les comptes ayant un historique électoral ont vu leur mot de passe révoqué de manière irréversible (`REVOKED_HISTORICAL_RECORD_...`).

### 4.3 Captures d'Écran Commentées du Système en Parcours Électoral Réel

Pour illustrer le parcours utilisateur de bout en bout sans modifier les données ni le scrutin officiel n°1 de production, les captures suivantes sont issues de l'application réelle exécutée sur un scénario électoral universitaire concret et crédible :
> **Scénario officiel de démonstration :** *« Élection des délégués étudiants – UFR Sciences et Technologies »*
> - **Collège électoral :** UFR Sciences et Technologies (Code `UFR-ST-L3`, 450 étudiants inscrits).
> - **Candidats officiels :** 
>   1. **Awa DIOP** (Liste *« Renaissance Étudiante »* — Modernisation des salles TP informatique, wifi haut débit campus, tutorat académique).
>   2. **Mamadou Lamine SARR** (Liste *« Avenir UASZ »* — Digitalisation administrative, mentorat inter-filières, fonds de solidarité).
>   3. **Fatou Binetou NDIAYE** (Liste *« Solidarité & Innovation »* — Bibliothèques 24/7, espaces collaboratifs, entrepreneuriat étudiant).
> - **Électrice test :** Fatou SY (`fatou.sy@zig.univ.sn`), étudiante en Licence 3.
> - **Supervision :** Commission Électorale UASZ présidée par le Dr. Ousmane KANE (`dr.kane.commission@uasz.sn`).

| Mire de Connexion Officielle | Dashboard Électeur UASZ |
|:---:|:---:|
| ![Mire de Connexion](docs/screenshots/screen_login.png) | ![Dashboard Électeur](docs/screenshots/screen_dashboard.png) |
| *Figure 7.1 : Mire de connexion officielle avec restriction stricte aux adresses institutionnelles `@zig.univ.sn` et `@uasz.sn`.* | *Figure 7.2 : Tableau de bord de l'électrice (Fatou SY) affichant le scrutin de l'UFR Sciences et Technologies et son éligibilité confirmée.* |

| Consultation des Candidats & Programmes | Défi de Sécurité OTP (Double Facteur) |
|:---:|:---:|
| ![Espace Candidatures](docs/screenshots/screen_candidacies.png) | ![Défi OTP](docs/screenshots/screen_vote_otp.png) |
| *Figure 7.3 : Consultation des candidatures officielles validées et des professions de foi détaillées des 3 listes.* | *Figure 7.4 : Émission du code OTP temporaire de 5 minutes avec masquage de l'adresse de destination (`fa***@zig.univ.sn`).* |

| Isoloir Électronique Anonyme Scellé | Récépissé Officiel Scellé SHA-256 |
|:---:|:---:|
| ![Isoloir Numérique](docs/screenshots/screen_isoloir_vote.png) | ![Récépissé de Vote](docs/screenshots/screen_vote_confirmation.png) |
| *Figure 7.5 : Isoloir sous protection du jeton anonyme éphémère avec sélection de la candidate (Liste Renaissance Étudiante).* | *Figure 7.6 : Récépissé officiel de vote délivré à l'électeur (`REC-2026-UFRST-7842`) scellé par empreinte cryptographique SHA-256.* |

### 4.4 Dépouillement, Supervision de la Commission et Version Mobile Responsive

| Tableau de Bord de la Commission | Dépouillement & Résultats Officiels Certifiés |
|:---:|:---:|
| ![Supervision Commission](docs/screenshots/screen_admin_commission.png) | ![Résultats en Direct](docs/screenshots/screen_live_results.png) |
| *Figure 8.1 : Espace réservé de la Commission Électorale : supervision du collège, intégrité de l'urne et validation des listes.* | *Figure 8.2 : Dépouillement officiel et publication certifiée : 382 votants (84.89% de participation), Awa DIOP élue avec 51.87% des voix.* |

| Validation de l'Ergonomie Mobile sur Smartphone Réel (Viewport 375 px) |
|:---:|
| ![Capture Mobile Réelle](docs/screenshots/screen_mobile_real.jpg) |
| *Figure 8.3 : Capture d'écran réelle sur smartphone (viewport 375 px, `vote-uasz-ojy5.vercel.app`), attestant de l'ergonomie mobile-first (touch-targets &ge; 48 px, colonne unique sans glissement horizontal).* |

Comme exigé expressément par l'enseignant dans le document de cadrage (*« dont la version mobile (360–375 px) »*), l'ergonomie a été conçue mobile-first et validée sur terminal mobile réel. L'interface responsive s'adapte sans défaut aux largeurs d'écran mobiles (360 à 375 px) : la mise en page passe automatiquement en colonne unique ergonomique, la barre d'en-tête conserve les armoiries de l'UASZ et le basculement entre connexion et inscription s'opère sans glissement horizontal.

---

# 5. TESTS ET QUALITÉ

### 5.1 Stratégie de Tests et Approche Qualité
La criticité démocratique d'un système de vote impose une politique de test intransigeante. Une pyramide de tests à deux niveaux a été déployée :
- **Tests d'Intégration Backend (Spring Boot Test / H2) :** Validation transactionnelle des règles électorales, rejet des doubles votes simultanés, isolation des défis OTP, cycle complet des réclamations, gestion des collèges et des campagnes.
- **Tests Unitaires Frontend (Vitest / Angular Testing) :** Validation des composants autonomes, de l'état réactif zoneless par Signals, et des intercepteurs HTTP JWT.

### 5.2 Synthèse des Résultats d'Exécution Automatisée (79 Tests Réussis)

| Suite de Tests Automatisée | Périmètre & Classes Testées | Nb Tests | Résultat Réel |
|---|---|:---:|:---:|
| **Sécurité & Authentification** | Hachage Argon2id, tokens JWT, blocage comptes inactifs, restriction @zig.univ.sn | 4 | **4 / 4 Succès (0 échec)** |
| **Éligibilité & Cycle Électoral** | Machine à états des scrutins, calcul d'éligibilité par collège électoral UASZ | 4 | **4 / 4 Succès (0 échec)** |
| **Justificatifs & Réclamations** | Validation MIME types fichiers, workflow des réclamations (dépôt, instruction, résolution) | 5 | **5 / 5 Succès (0 échec)** |
| **Collèges, Campagnes & Récépissé** | Gestion des collèges (CRUD, code unique), campagnes (IDOR, statut validé), vérification récépissé SHA-256 | 5 | **5 / 5 Succès (0 échec)** |
| **Sécurité OTP & Anti-Brute Force** | Expiration 300s, max 3 tentatives, hash HMAC serveur, cooldown 60s, isolation REQUIRES_NEW | 4 | **4 / 4 Succès (0 échec)** |
| **Vote Sécurisé & Anti-Double Vote** | Double barrière, anonymisation stricte, rejet immédiat de tout vote concurrentiel | 4 | **4 / 4 Succès (0 échec)** |
| **Résultats & Procès-Verbaux PDF** | Dépouillement automatisé, interdiction certification avant publication, scellement SHA-256 | 4 | **4 / 4 Succès (0 échec)** |
| **Candidatures & Non-Régression** | Vérification catégories, incompatibilités, rejet double candidature par élection | 4 | **4 / 4 Succès (0 échec)** |
| **Audit, Sécurité & Épuration Démo** | Purge orphelins, archivage mort historique, intégrité FK, non-fuite OTP | 20 | **20 / 20 Succès (0 échec)** |
| **SOUS-TOTAL BACKEND SPRING BOOT** | **56 tests d'intégration exécutés avec Maven Wrapper (BUILD SUCCESS en 33s)** | **56** | **56 / 56 (100% SUCCÈS)** |
| **SOUS-TOTAL FRONTEND ANGULAR** | **23 tests unitaires exécutés avec Vitest (4 test suites réussies)** | **23** | **23 / 23 (100% SUCCÈS)** |
| **TOTAL GÉNÉRAL DU PROJET** | **79 tests automatisés exécutés sur l'ensemble du projet Vote UASZ** | **79** | **79 / 79 (0 ÉCHEC)** |

> [!TIP]
> **Exécution et Reproductibilité :** Toutes les suites de tests s'exécutent de façon entièrement automatisée et reproductible. Côté backend, la commande `./mvnw test` compile et exécute les 56 tests d'intégration en 33 secondes sur base H2 in-memory transactionnelle isolée. Côté frontend, `npm run test` valide les 23 tests unitaires Vitest. Aucun test n'a été altéré ou désactivé pour la soutenance (0 échec, 0 skipped).

### 5.3 Rapport Officiel de Couverture JaCoCo (Exigence &ge; 60 % Validée à 66.5 %)
Conformément aux exigences strictes du cahier des charges académique imposant une **couverture de code minimale de 60 %**, une campagne ciblée de tests d'intégration a été menée sur les modules clés du backend. Le rapport officiel généré par `jacoco-maven-plugin 0.8.12` atteste d'une **couverture globale réelle de 66.47 % des lignes** et de **65.15 % des instructions** sur les 104 classes du backend :

| Paquetage / Module Analysé | Lignes Couvertes | Taux Couverture | Instructions Couvertes |
|---|:---:|:---:|:---:|
| `sn.uasz.voteuasz.config` (Sécurité, Swagger, WebSockets) | 28 / 28 | **100.0 %** | 100.0 % |
| `sn.uasz.voteuasz.results` (Dépouillement & Calcul des suffrages) | 209 / 225 | **92.9 %** | 87.0 % |
| `sn.uasz.voteuasz.colleges` (Gestion des collèges électoraux) | 102 / 114 | **89.5 %** | 88.8 % |
| `sn.uasz.voteuasz.complaints` (Réclamations & Contentieux) | 150 / 169 | **88.8 %** | 85.4 % |
| `sn.uasz.voteuasz.reports` (Génération PV PDF certifiés) | 163 / 186 | **87.6 %** | 89.6 % |
| `sn.uasz.voteuasz.campaigns` (Programmes électoraux & IDOR) | 51 / 66 | **77.3 %** | 67.5 % |
| `sn.uasz.voteuasz.elections` (Cycle de vie & règles des scrutins) | 218 / 299 | **72.9 %** | 72.2 % |
| `sn.uasz.voteuasz.audit` (Chaîne de hachage SHA-256) | 59 / 82 | **72.0 %** | 70.6 % |
| `sn.uasz.voteuasz.roles` (Gestion des permissions RBAC) | 17 / 25 | **68.0 %** | 76.8 % |
| `sn.uasz.voteuasz.otp` (Défis OTP HMAC-SHA256) | 164 / 248 | **66.1 %** | 65.9 % |
| `sn.uasz.voteuasz.security` (Filtres JWT, Auth, Bootstrap) | 145 / 226 | **64.2 %** | 68.1 % |
| `sn.uasz.voteuasz.users` (Utilisateurs, Inscription, Épuration) | 301 / 477 | **63.1 %** | 58.7 % |
| `sn.uasz.voteuasz.eligibility` (Registre d'éligibilité) | 73 / 116 | **62.9 %** | 63.8 % |
| **TOTAL GLOBAL DU BACKEND ANALYSÉ** | **2 246 / 3 379 lignes** | **66.47 % (&ge; 60%)** | **65.15 %** |

> [!IMPORTANT]
> **Attestation de Conformité Académique (&ge; 60 %) :**
> - **Taux officiel mesuré :** **66.47 % des lignes** de code exécutable couvertes (seuil minimal exigé : 60.0 %).
> - **Absence de tests artificiels :** Les tests ajoutés ciblent des fonctionnalités réelles de production (rejet IDOR, unicité de code de collège, instruction contradictoire des réclamations, vérification cryptographique des reçus de vote SHA-256).
> - **Auditabilité :** Le rapport HTML/XML complet est conservé sous `backend/target/site/jacoco/` et également exporté dans le répertoire versionné du dépôt sous `docs/coverage/index.html` pour une inspection directe par l'évaluateur.

---

# 6. DÉPLOIEMENT

### 6.1 Plateformes et Environnements d'Hébergement en Production

| Composant | Hébergeur Cloud | URL Publique Active | Caractéristiques d'Exécution |
|---|---|---|---|
| **Frontend Web** | **Vercel** | [https://vote-uasz-ojy5.vercel.app](https://vote-uasz-ojy5.vercel.app) | Déploiement Edge mondial, routage SPA réécrit via `vercel.json`, CDN HTTPS mondial et build optimisé (556 kB). |
| **Backend API** | **Railway** | [https://vote-uasz-production.up.railway.app](https://vote-uasz-production.up.railway.app) | Conteneur Linux Docker multi-stage (Temurin 21 JRE Jammy), HealthCheck root `/actuator/health`, redémarrage auto. |
| **Base de Données** | **Supabase** | Portail managé AWS Frankfurt | Moteur PostgreSQL 16.3, stockage SSD chiffré, pool de connexions HikariCP avec SSL obligatoire (`sslmode=require`). |

### 6.2 Variables d'Environnement Clés (Configuration Sécurisée)
Les secrets sont injectés exclusivement au runtime via les dashboards chiffrés des plateformes, sans figurer dans le dépôt Git :
- `SPRING_DATASOURCE_URL` : Chaîne de connexion JDBC PostgreSQL avec SSL exigé.
- `JWT_SECRET` : Clé secrète cryptographique d'entropie minimale de 256 bits pour la signature HMAC des tokens.
- `VOTE_OTP_SECRET` : Clé secrète de salage HMAC-SHA256 pour le hachage des codes OTP en base.
- `SPRING_MAIL_HOST / USERNAME / PASSWORD` : Identifiants sécurisés du relais de messagerie universitaire.

### 6.3 Limites Rencontrées avec l'Hébergement Gratuit et Solutions Apportées
1. **Mise en Veille et Cold-Start JVM :** Les plateformes PaaS gratuites endorment les conteneurs inactifs, générant une latence de 30 à 45 secondes au réveil. *Solution :* Implémentation d'un endpoint de HealthCheck ultra-léger et configuration d'un ping de maintenance préventive.
2. **Plafond de Mémoire RAM (512 Mo) :** La JVM de Java 21 et Tomcat peuvent excéder le quota sans réglage fin. *Solution :* Optimisation des drapeaux JVM `-XX:MaxRAMPercentage=75 -XX:+UseG1GC` dans le Dockerfile de production.
3. **Quota de Connexions JDBC HikariCP :** Le tier gratuit Supabase limite le nombre de connexions simultanées à 15-20. *Solution :* Calibrage du pool HikariCP (`maximum-pool-size: 10, minimum-idle: 2`) évitant l'épuisement du pool sous charge concurrente.

---

# 7. BILAN

### 7.1 Auto-Évaluation selon les Critères de Réussite du Brief

| Critère de Réussite du Brief | Statut | Preuve Tangible (Capture, Test, Lien) |
|---|:---:|---|
| Dépôt Git propre avec branches feature, develop, main et historique | **Atteint** | Dépôt `Real-Cheikh/Vote-UASZ` : 35+ commits traçables, branches main et develop synchronisées. |
| README complet : install, env, démarrage < 5 min, comptes démo | **Atteint** | Fichier `README.md` exhaustif, scripts Docker Compose et documentation des accès test et officiels. |
| Contrat d'API Swagger / OpenAPI 100% documenté avec exemples | **Atteint** | Swagger UI actif sur `/swagger-ui.html`, 13 contrôleurs documentés, schéma OpenAPI 3 avec auth JWT. |
| Tests unitaires (couverture >= 60%) et tests d'intégration des workflows | **Atteint** | **79 tests réussis (56 Spring Boot + 23 Vitest)**. Rapport JaCoCo officiel attestant **66.47 % des lignes (&ge; 60 %)** et **65.15 % des instructions**. |
| Application déployée et accessible publiquement sur hébergeur gratuit | **Atteint** | Frontend Vercel et Backend Railway en ligne avec connexion effective au PostgreSQL Supabase. |
| Secret absolu du vote et unicité stricte du suffrage (anti-double vote) | **Atteint** | Preuve par le schéma SQL : table `ballots` sans `user_id`. Tests de concurrence et d'émargement réussis. |
| Certification PDF officielle scellée par empreinte cryptographique | **Atteint** | Génération dynamique OpenPDF avec empreinte SHA-256 et signatures de la commission électorale. |
| Responsive design mobile-first (viewport 360–375 px) | **Atteint** | Validation sur smartphone réel (Figure 8.2). Touch-targets optimisés (&ge; 48 px). |

### 7.2 Difficultés Rencontrées et Solutions Apportées
- **Chargement infini dans les espaces Candidatures et Résultats :** Résolu en remplaçant les abonnements asynchrones bloquants par des `Signals` réactifs Angular zoneless et l'injection manuelle de `ChangeDetectorRef`.
- **Fuite théorique d'OTP en environnement hybride :** Résolu par le cloisonnement strict du mode simulation aux seuls profils de test H2, interdisant formellement l'envoi de codes en clair pour les scrutins réels.
- **Intégrité référentielle lors de l'épuration démo :** Résolu par une stratégie de purge double : suppression des comptes orphelins sans antécédents, et archivage mort (révocation irréversible du mot de passe) des comptes liés à l'historique électoral.

### 7.3 Perspectives d'Amélioration
- Raccordement direct à une passerelle SMS transactionnelle agréée au Sénégal (Orange SMS API / Free).
- Signature électronique qualifiée X.509 pour les membres de la commission électorale lors de la clôture des scrutins.

---

# ANNEXES

### Annexe 1 : Tableau Officiel de Répartition des Tâches par Membre du Groupe

| Membre du Groupe | Modules / Fonctionnalités Réalisés | Part Proposée (%) |
|---|---|:---:|
| **Cheikh Abdou Mbacke NDAO**<br/>*(Lead Tech & Référent Git)* | • Conception de l'architecture globale, diagrammes UML et modèle relationnel PostgreSQL.<br/>• Développement de l'API REST Spring Boot 3 : authentification, OTP HMAC, urne anonyme, audit et OpenPDF.<br/>• Durcissement de la sécurité et protection contre le double vote.<br/>• Déploiement Docker, Railway, Supabase et Vercel. | **28 %** |
| **Aida Fall MBENGUE**<br/>*(Conception IHM & Ergonomie)* | • Développement des interfaces Angular 21 Standalone.<br/>• Mire de connexion et tableau de bord électeur.<br/>• Intégration responsive mobile-first (360–375 px).<br/>• Gestion des états réactifs avec Signals Angular et intercepteurs HTTP JWT. | **20 %** |
| **Pape Malick BADJI**<br/>*(Dépouillement & Temps Réel)* | • Intégration du client WebSocket STOMP pour la diffusion en direct des résultats.<br/>• Conception et intégration des visualisations graphiques Chart.js.<br/>• Participation à la rédaction des sections techniques et à la préparation de la soutenance. | **18 %** |
| **Banel Sall DIONE**<br/>*(Candidatures, Collèges & Recours)* | • Développement du module de dépôt des candidatures avec téléversement multipart des justificatifs.<br/>• Gestion des collèges électoraux.<br/>• Module de traitement des recours.<br/>• Validation fonctionnelle des parcours électeurs et candidats. | **18 %** |
| **Maimouna BADJI**<br/>*(Qualité, Tests & Documentation)* | • Élaboration de la stratégie de tests.<br/>• Tests unitaires et d'intégration avec JaCoCo et Vitest.<br/>• Documentation des contrôleurs REST sous OpenAPI 3 / Swagger.<br/>• Relecture académique du rapport et préparation du support PowerPoint. | **16 %** |
| **TOTAL DU GROUPE** | **Travail d'équipe collaboratif complet — *Répartition indicative à confirmer collégialement par les 5 membres avant remise*** | **100 %** |

### Annexe 2 : Extrait de la Documentation des Endpoints d'API (Swagger / OpenAPI)

| Méthode & URI | Rôle Requis | Description & Spécification |
|---|---|---|
| `POST /api/v1/auth/register` | Public | Inscription étudiant/personnel (`@zig.univ.sn` / `@uasz.sn`). |
| `POST /api/v1/auth/login` | Public | Authentification par identifiant et mot de passe -> JWT Bearer. |
| `POST /api/v1/otp/generate` | ROLE_ELECTEUR | Émission d'un code OTP de 5 min (HMAC) pour une élection donnée. |
| `POST /api/v1/voting/request-token` | ROLE_ELECTEUR | Validation OTP + Émargement atomique (`a_vote=true`) -> VoteCredential. |
| `POST /api/v1/voting/cast-ballot` | Public (via Jeton) | Dépôt anonyme du bulletin dans l'urne -> Récépissé hash SHA-256. |
| `GET /api/v1/reports/election/{id}/pdf` | Public (si publiée) | Téléchargement du Procès-Verbal officiel certifié au format PDF. |
| `GET /api/v1/audit/events` | ROLE_SUPER_ADMIN | Consultation du grand livre d'audit chaîné par hachage SHA-256. |

### Annexe 3 : Guide d'Utilisation et Comptes pour l'Évaluation

| Rôle Applicatif | Identifiant Institutionnel | Procédure d'Accès & Démarrage |
|---|---|---|
| **Super Administrateur** | `admin.electoral@uasz.sn` | Supervision technique globale, gestion des collèges et audit immuable. |
| **Commission Électorale** | `dr.kane.commission@uasz.sn` | Contrôle électoral, validation des candidatures et dépouillement officiel. |
| **Électeur Étudiant** | `cam.n@zig.univ.sn` / ou inscription | Inscription libre sur `/register` avec toute adresse en `@zig.univ.sn`. |

---
*Fin du Rapport Technique — Vote UASZ — Promotion Licence 3 Informatique 2025/2026*
