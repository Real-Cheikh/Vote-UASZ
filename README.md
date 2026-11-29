# VoteUASZ — Plateforme Électorale Universitaire Sécurisée (Projet P3)

**Université Assane Seck de Ziguinchor (UASZ)**  
**UFR des Sciences et Technologies — Département Informatique**  
**Formation :** Licence 3 Informatique (L3 2I) — Année Académique 2025/2026  
**Enseignant Responsable :** M. Khalifa Gaye  

---

### Membres du Groupe (Projet P3)
1. **Cheikh Abdou Mbacke Ndao** — *Lead Tech & Référent Git*
2. **Aida Fall Mbengue** — *Lead Frontend Angular & UX*
3. **Pape Malick Badji** — *Lead Sécurité & Moteur Cryptographique*
4. **Banel Sall Dione** — *Lead Base de Données & Assurance Qualité*
5. **Maimouna Badji** — *Lead Documentation & Déploiement Cloud*

---

## 1. Présentation Générale

**VoteUASZ** est une plateforme web moderne et sécurisée conçue spécifiquement pour dématérialiser et fiabiliser l'organisation des scrutins électoraux au sein de l'Université Assane Seck de Ziguinchor :
- Élections des délégués étudiants (par UFR, département et promotion).
- Élections des représentants des personnels enseignant et administratif.
- Scrutins institutionnels universitaires.

### Principes et Garanties Fondamentales
- **Unicité stricte du vote :** Double émargement rendu impossible au niveau transactionnel (`voted = true`).
- **Anonymat absolu de l'urne :** Découplage architectural strict entre l'identité de l'électeur (`VoteCredential`) et le bulletin déposé (`Ballot`), rendant impossible tout rapprochement nominatif.
- **Authentification forte & Mots de passe :** Hachage en **Argon2id** (64 Mo de mémoire, 3 itérations) avec contrôle du domaine institutionnel (`@zig.univ.sn` et `@uasz.sn`).
- **Validation à deux facteurs (OTP) :** Code OTP à 6 chiffres émis lors de l'accès à l'isoloir, validité de 300 s (5 min), maximum 3 tentatives, signature HMAC-SHA256 en base.
- **Journal d'audit immuable :** Chaînage cryptographique SHA-256 (*Hash-chaining*) de chaque événement électoral sensible.
- **Procès-verbal officiel certifié :** Génération automatique d'un rapport PDF scellé par une empreinte d'intégrité SHA-256 dès la clôture et la publication du dépouillement.
- **Diffusion temps réel :** Transmission en direct des résultats électoraux via **WebSocket STOMP**.

---

## 2. Architecture Technique

Le projet est structuré sous forme de monorepo :

```
VoteUASZ/
├── backend/                  # API REST Spring Boot 3.3.5 (Java 21 LTS, Spring Security, Flyway, OpenPDF)
│   ├── src/main/java/sn/uasz/voteuasz/
│   │   ├── auth/             # Connexion, JWT, renouvellement de session
│   │   ├── users/            # Gestion des comptes utilisateurs universitaires
│   │   ├── roles/            # Contrôle d'accès RBAC (Admin, Commission, Candidat, Électeur)
│   │   ├── colleges/         # Collèges électoraux (UFR, départements, filières)
│   │   ├── elections/        # Gestion des scrutins, cycles de vie (DRAFT -> PUBLISHED)
│   │   ├── candidacies/      # Dépôt et validation des candidatures et pièces jointes
│   │   ├── campaigns/        # Programmes électoraux des candidats
│   │   ├── eligibility/      # Calcul dynamique d'éligibilité des électeurs
│   │   ├── otp/              # Service de génération et validation OTP HMAC-SHA256
│   │   ├── voting/           # Moteur d'isoloir électronique et urne anonymisée
│   │   ├── results/          # Dépouillement automatisé et diffusion WebSocket
│   │   ├── reports/          # Génération du Procès-Verbal officiel en PDF scellé
│   │   ├── complaints/       # Gestion des contentieux électoraux
│   │   ├── audit/            # Journal d'audit avec chaînage cryptographique
│   │   ├── config/           # OpenAPI Swagger, WebSocket STOMP, CORS
│   │   └── security/         # Filtres JWT, Argon2id, Bootstrapping administrateur
│   ├── src/main/resources/db/migration/ # Migrations versionnées Flyway (V1 à V7)
│   ├── pom.xml               # Configuration Maven et plugins JaCoCo
│   └── Dockerfile            # Image multi-stage Docker Java 21
├── frontend/                 # Application Web Responsive Angular 21 & PWA (HTML5, SCSS, Chart.js)
│   ├── src/app/              # Composants, services, guards et intercepteurs JWT
│   ├── package.json          # Dépendances npm et scripts de tests Vitest
│   └── Dockerfile            # Image multi-stage Nginx
├── docs/                     # Documentation académique et livrables
│   ├── coverage/             # Export versionné du rapport JaCoCo HTML (docs/coverage/index.html)
│   ├── uml/                  # Diagrammes UML (Cas d'utilisation, Classes, Séquences, Architecture)
│   ├── screenshots/          # Captures d'écran commentées du parcours électoral
│   ├── architecture.md       # Spécification détaillée de l'architecture logicielle
│   ├── security.md           # Analyse des vecteurs de sécurité et cryptographie
│   └── deployment.md         # Procédures de déploiement Cloud (Railway & Vercel)
├── compose.yaml              # Déploiement multi-conteneurs Docker Compose
├── .env.example              # Gabarit des variables d'environnement
├── README.md                 # Documentation d'accueil et d'évaluation (Livrable 2)
├── P3_VoteUASZ_Rapport.pdf   # Rapport technique officiel final (Livrable 6)
└── P3_VoteUASZ_Rapport.md    # Source Markdown modifiable du rapport
```

---

## 3. Prérequis Système

Pour compiler, exécuter ou tester la plateforme en local :
- **Java Development Kit (JDK) :** Version **21 LTS** (`Eclipse Temurin 21` ou `Oracle JDK 21`).
- **Apache Maven :** Version **3.9+** (le wrapper `./mvnw` ou `mvnw.cmd` est inclus à la racine du backend).
- **Node.js :** Version **20.x LTS** ou **22.x LTS** avec **npm 10+**.
- **PostgreSQL :** Version **16+** (si exécution locale hors conteneur).
- **Docker & Docker Compose :** Recommandé pour démarrer l'ensemble des composants en moins de 5 minutes.
- **Navigateur Web :** Chrome, Firefox, Edge ou Safari (support Desktop et Mobile Responsive).

---

## 4. Démarrage Rapide (< 5 minutes)

### Méthode 1 : Démarrage Clé en Main avec Docker Compose (Recommandé)

Cette méthode installe et interconnecte automatiquement la base de données PostgreSQL 16, l'API REST Spring Boot 3 et l'interface Web Angular.

```powershell
# 1. Cloner le dépôt et se placer dans le projet
git clone https://github.com/CheikhAbdouMbackeNdao/VoteUASZ.git
cd "Vote UASZ"

# 2. Copier le fichier des variables d'environnement
cp .env.example .env

# 3. Démarrer l'ensemble des services en arrière-plan
docker compose up -d --build
```

**Accès aux services locaux :**
- **Interface Web Électeur & Admin :** [http://localhost:4200](http://localhost:4200)
- **API REST Backend :** [http://localhost:8080/api/v1](http://localhost:8080/api/v1)
- **Documentation Swagger UI :** [http://localhost:8080/api/v1/swagger-ui.html](http://localhost:8080/api/v1/swagger-ui.html)
- **Base de données PostgreSQL :** `localhost:5432` (Base : `voteuasz_db`, User : `voteuasz_user`)

Pour arrêter l'environnement :
```powershell
docker compose down
```

---

### Méthode 2 : Démarrage Manuel Composant par Composant

#### Étape A : Base de données PostgreSQL
Assurez-vous qu'un serveur PostgreSQL 16 est actif sur le port 5432 avec une base nommée `voteuasz_db` :
```sql
CREATE DATABASE voteuasz_db;
CREATE USER voteuasz_user WITH ENCRYPTED PASSWORD 'YOUR_DB_PASSWORD_HERE';
GRANT ALL PRIVILEGES ON DATABASE voteuasz_db TO voteuasz_user;
```

#### Étape B : Démarrage du Backend Spring Boot
```powershell
cd backend
# Sous Windows :
.\mvnw.cmd spring-boot:run
# Sous Linux / macOS :
./mvnw spring-boot:run
```
*Le backend s'initialise sur le port `8080` et exécute automatiquement les migrations Flyway.*

#### Étape C : Démarrage du Frontend Angular
Dans un second terminal :
```powershell
cd frontend
npm install
npm start
```
*L'application cliente est accessible sur `http://localhost:4200` avec rechargement à chaud.*

---

## 5. Configuration des Variables d'Environnement

Un fichier `.env.example` est présent à la racine du projet. En production ou en environnement de développement local, les variables suivantes pilotent l'exécution (les secrets réels sont injectés via l'environnement d'exécution) :

| Variable | Description | Gabarit / Exemple Sécurisé |
| :--- | :--- | :--- |
| `SPRING_DATASOURCE_URL` | URL de connexion JDBC vers PostgreSQL | `jdbc:postgresql://localhost:5432/voteuasz_db` |
| `SPRING_DATASOURCE_USERNAME`| Utilisateur de la base de données | `voteuasz_user` |
| `SPRING_DATASOURCE_PASSWORD`| Mot de passe de la base de données | `YOUR_DB_PASSWORD_HERE` |
| `JWT_SECRET` | Clé secrète hexadécimale SHA-256 pour signature JWT | `YOUR_JWT_SECRET_KEY_MIN_64_HEX_HERE` |
| `JWT_EXPIRATION_MS` | Durée de validité du jeton d'accès (ms) | `900000` (15 minutes) |
| `JWT_REFRESH_EXPIRATION_MS`| Durée de validité du jeton de rafraîchissement | `86400000` (24 heures) |
| `OTP_EXPIRATION_SECONDS` | Durée de vie du code OTP dans l'isoloir | `300` (5 minutes) |
| `OTP_MAX_ATTEMPTS` | Nombre maximal de tentatives de saisie OTP | `3` |
| `INITIAL_ADMIN_EMAIL` | Email de l'administrateur initial au bootstrap | `admin.electoral@uasz.sn` |
| `INITIAL_ADMIN_PASSWORD` | Mot de passe administrateur initial | `YOUR_INITIAL_ADMIN_PASSWORD_HERE` |
| `CORS_ALLOWED_ORIGINS` | Origines autorisées pour les requêtes cross-domain | `http://localhost:4200,https://*.vercel.app` |
| `BACKEND_PUBLIC_URL` | URL publique du backend pour le client web | `https://vote-uasz-production.up.railway.app` |

---

## 6. Comptes d'Évaluation & Démonstration

Pour tester les différents rôles utilisateurs en soutenance ou évaluation académique, les profils institutionnels suivants sont prévus. Conformément aux bonnes pratiques de sécurité et pour éviter la divulgation de secrets sur un dépôt public, les mots de passe sont configurés dans le fichier `.env` local ou fournis dans la fiche d'évaluation :

| Rôle Utilisateur | Adresse Email Institutionnelle | Mot de Passe (Défini en local / Éval) | Profil & Scénario de Test |
| :--- | :--- | :--- | :--- |
| **Super Administrateur** | `admin.electoral@uasz.sn` | *Défini dans `.env` (`INITIAL_ADMIN_PASSWORD`)* | Création de scrutins, gestion des collèges, validation des listes |
| **Commissaire Électoral** | `commission.info@uasz.sn` | *Transmis pour l'évaluation* | Supervision du scrutin, surveillance de l'émargement, publication |
| **Candidat Électeur** | `candidat.informatique@zig.univ.sn` | *Transmis pour l'évaluation* | Dépôt de candidature, téléversement de profession de foi |
| **Électeur Test 1 (L3-INFO)** | `etudiant.test1@zig.univ.sn` | *Transmis pour l'évaluation* | Électeur UFR ST, accès à l'isoloir, vote avec code OTP |
| **Électeur Test 2 (L3-INFO)** | `etudiant.test2@zig.univ.sn` | *Transmis pour l'évaluation* | Deuxième électeur permettant de valider le dépouillement |

> [!NOTE]
> En environnement de démonstration / test local, le code OTP à 6 chiffres peut être consulté directement dans l'interface de simulation ou dans la console backend si l'envoi de mail SMTP n'est pas configuré.

---

## 7. Documentation de l'API REST (Swagger & OpenAPI)

L'API VoteUASZ expose une documentation interactive conforme à la norme **OpenAPI 3.0** :
- **Swagger UI en Production :** [https://vote-uasz-production.up.railway.app/swagger-ui.html](https://vote-uasz-production.up.railway.app/swagger-ui.html)
- **Spécification OpenAPI JSON :** [https://vote-uasz-production.up.railway.app/v3/api-docs](https://vote-uasz-production.up.railway.app/v3/api-docs)
- **Swagger UI en Local :** [http://localhost:8080/api/v1/swagger-ui.html](http://localhost:8080/api/v1/swagger-ui.html)

### Principaux Endpoints Documentés
- `POST /api/v1/auth/register` : Inscription avec contrôle du domaine universitaire UASZ.
- `POST /api/v1/auth/login` : Authentification et délivrance des tokens JWT + Refresh.
- `GET /api/v1/elections` : Consultation des scrutins publics ou selon l'éligibilité.
- `POST /api/v1/candidacies` : Soumission de dossier de candidature avec pièces justificatives multipart.
- `POST /api/v1/voting/issue-otp` : Émission d'un code OTP sécurisé pour entrer dans l'isoloir.
- `POST /api/v1/voting/cast` : Dépôt du bulletin chiffré dans l'urne avec émargement atomique irréversible.
- `GET /api/v1/results/{id}` : Consultation des résultats après clôture officielle du scrutin.
- `GET /api/v1/reports/election/{id}/pv` : Téléchargement du Procès-Verbal officiel au format PDF scellé.
- `GET /api/v1/audit/logs` : Consultation du journal d'audit cryptographiquement chaîné (Super Admin).

---

## 8. Tests Automatisés & Couverture de Code (JaCoCo)

Le projet intègre une suite complète de **79 tests automatisés** validant l'ensemble de la logique métier, la sécurité cryptographique et les composants d'interface.

### Exécution des Tests Backend & Couverture JaCoCo
```powershell
cd backend
# Lancer les 56 tests Spring Boot et générer le rapport JaCoCo
.\mvnw.cmd clean test
```
- **Rapport de couverture JaCoCo généré :** `backend/target/site/jacoco/index.html`
- **Rapport JaCoCo exporté et versionné dans le dépôt :** [`docs/coverage/index.html`](file:///c:/Users/hp/Desktop/Vote%20UASZ/docs/coverage/index.html)

**Résultats officiels JaCoCo de la suite de tests :**
- **Couverture des lignes (Line Coverage) :** **66,47 %** (Supérieure au seuil minimal de 60 % exigé par le cahier des charges).
- **Couverture des instructions (Instruction Coverage) :** **65,15 %**.
- **Classes couvertes :** 104 classes métier et techniques.
- **Taux de succès :** **100 % de réussite** (56/56 tests backend passés, 0 échec, 0 erreur).

### Exécution des Tests Frontend (Vitest)
```powershell
cd frontend
npm test
```
- **Résultats :** 4 suites de tests validées avec succès (**23 tests unitaires et composants passés**).

---

## 9. Déploiement en Ligne (Environnement Public)

La solution VoteUASZ est entièrement déployée et accessible publiquement :
- **Application Web Frontend (Vercel) :** [https://vote-uasz-ojy5.vercel.app](https://vote-uasz-ojy5.vercel.app)
- **API REST Backend (Railway) :** [https://vote-uasz-production.up.railway.app](https://vote-uasz-production.up.railway.app)
- **Base de Données Cloud (Supabase PostgreSQL 16) :** Hébergée en région `eu-west-1` avec pooler de sessions.

---

## 10. Synthèse des Livrables Académiques (L3 2I)

Conformément au document officiel *« Consignes, livrables et rapport des projets L3 2I »* de M. Khalifa Gaye :

| Livrable Officiel | Format & Support | Statut & Emplacement dans le Dépôt |
| :--- | :--- | :--- |
| **Livrable 1 : Dépôt Git** | Dépôt Git avec branches `main`, `develop`, `feature/*` | Déposé sur GitHub |
| **Livrable 2 : Fichier README.md** | Markdown complet à la racine du dépôt | Présent (`README.md` racine) |
| **Livrable 3 : Contrat d'API** | Spécification Swagger / OpenAPI interactive | Accessible en local et en ligne (`/swagger-ui.html`) |
| **Livrable 4 : Tests & Couverture** | 79 tests automatisés + Rapport JaCoCo &ge; 60% | Tests dans `backend/src/test/` et rapport dans [`docs/coverage/index.html`](file:///c:/Users/hp/Desktop/Vote%20UASZ/docs/coverage/index.html) |
| **Livrable 5 : Application Déployée** | Hébergement Cloud fonctionnel (Frontend + Backend + DB) | En ligne sur Vercel + Railway + Supabase |
| **Livrable 6 : Rapport Technique** | Document académique PDF (15 pages) | [`P3_VoteUASZ_Rapport.pdf`](file:///c:/Users/hp/Desktop/Vote%20UASZ/P3_VoteUASZ_Rapport.pdf) |
| **Livrable 7 : Support de Soutenance** | Présentation synthétique | Prévu pour la soutenance orale |
