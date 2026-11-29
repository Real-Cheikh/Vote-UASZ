# Guide d'Installation et de Démarrage — Vote UASZ (Projet P3)

**Formation :** Licence 3 Informatique (L3 2I) — Université Assane Seck de Ziguinchor  
**Projet P3 :** Vote UASZ — Plateforme de Vote Électronique Sécurisée  
**Enseignant Responsable :** M. Khalifa Gaye  

---

## 1. Prérequis Système Vérifiés

Avant d'exécuter la plateforme en local, assurez-vous de disposer des environnements suivants :

| Composant | Version Minimale | Rôle dans le Projet |
| :--- | :--- | :--- |
| **Java Development Kit (JDK)** | **Java 21 LTS** | Compilation et exécution du backend Spring Boot 3.3.5 |
| **Node.js & npm** | **Node.js 20.x LTS ou 22.x LTS** (npm 10+) | Compilation et exécution du client web Angular 21 |
| **Docker & Docker Compose** | **Docker 24+ & Compose v2+** | Orchestration multi-conteneurs pour démarrage < 5 min |
| **PostgreSQL** (Optionnel si Docker) | **PostgreSQL 16+** | Système de gestion de base de données relationnelle |
| **Git** | **Git 2.40+** | Gestion des versions et récupération du dépôt |

---

## 2. Procédure de Démarrage Rapide (< 5 minutes via Docker Compose)

Cette méthode est la plus rapide et la plus fiable car elle configure automatiquement le réseau, la persistance PostgreSQL et les liaisons inter-services.

### Étape 1 : Clonage du Répertoire
```powershell
git clone https://github.com/Real-Cheikh/Vote-UASZ.git
cd "Vote UASZ"
```

### Étape 2 : Configuration des Variables d'Environnement
Copiez le modèle fourni `.env.example` vers un fichier `.env` :
```powershell
cp .env.example .env
```
*(Sous Windows PowerShell : `Copy-Item .env.example .env`)*

### Étape 3 : Démarrage des Conteneurs
```powershell
docker compose up -d --build
```
Docker va :
1. Télécharger l'image `postgres:16-alpine` et initialiser le conteneur de données.
2. Compiler le backend Java 21 Spring Boot et exécuter les migrations Flyway.
3. Compiler le frontend Angular et démarrer le serveur Nginx.

### Étape 4 : Vérification de l'Accès aux Services
- **Interface Client Web :** [http://localhost:4200](http://localhost:4200)
- **API REST Backend :** [http://localhost:8080/api/v1](http://localhost:8080/api/v1)
- **Documentation Swagger UI :** [http://localhost:8080/api/v1/swagger-ui.html](http://localhost:8080/api/v1/swagger-ui.html)
- **HealthCheck Actuator :** [http://localhost:8080/actuator/health](http://localhost:8080/actuator/health)

Pour arrêter les services :
```powershell
docker compose down
```

---

## 3. Démarrage Manuel Composant par Composant (Environnement Développeur)

### Étape A : Base de Données PostgreSQL
1. Assurez-vous qu'un serveur PostgreSQL 16 est actif sur le port `5432`.
2. Créez la base de données et l'utilisateur dédié :
```sql
CREATE DATABASE voteuasz_db;
CREATE USER voteuasz_user WITH ENCRYPTED PASSWORD 'YOUR_DB_PASSWORD_HERE';
GRANT ALL PRIVILEGES ON DATABASE voteuasz_db TO voteuasz_user;
```

### Étape B : Lancement du Backend Spring Boot
Ouvrez un terminal dans le sous-dossier `backend` :
```powershell
cd backend
# Sous Windows :
.\mvnw.cmd spring-boot:run
# Sous Linux / macOS :
./mvnw spring-boot:run
```
*Le serveur démarre sur le port 8080. Les migrations Flyway créent automatiquement l'ensemble des tables (V1 à V7).*

### Étape C : Lancement du Frontend Angular
Ouvrez un second terminal dans le sous-dossier `frontend` :
```powershell
cd frontend
npm install
npm start
```
*L'application cliente est accessible sur `http://localhost:4200` avec rechargement à chaud (Hot Reload).*

---

## 4. Exécution de la Suite Complète de Tests

Le projet intègre une suite de **79 tests automatisés** :

### 1. Tests Backend (56 tests Spring Boot)
```powershell
cd backend
.\mvnw.cmd clean test
```
*Les tests valident l'authentification, le hachage Argon2id, l'émission OTP, l'émargement atomique et le dépouillement.*  
*Le rapport JaCoCo est automatiquement généré dans `backend/target/site/jacoco/index.html` (couverture de 66,47 % des lignes).*

### 2. Tests Frontend (23 tests Vitest)
```powershell
cd frontend
npm test
```
*Les 4 suites de tests Vitest valident les formulaires, les intercepteurs JWT, les gardes de routage et les composants d'isoloir.*

---

## 5. Dépannage et Résolution des Incidents Fréquents

1. **Port 8080 déjà utilisé :**
   - Modifiez `SERVER_PORT=8081` dans votre fichier `.env` ou arrêtez le processus en conflit :
   ```powershell
   Get-Process -Id (Get-NetTCPConnection -LocalPort 8080).OwningProcess | Stop-Process
   ```
2. **Erreur de connexion PostgreSQL :**
   - Vérifiez que le service PostgreSQL est démarré (`net start postgresql-x64-16` sous Windows).
   - Vérifiez que la variable `SPRING_DATASOURCE_URL` pointe bien sur le bon hôte et le bon port.
3. **Erreur CORS entre Frontend et Backend :**
   - Vérifiez que `CORS_ALLOWED_ORIGINS` dans `.env` contient bien `http://localhost:4200`.
