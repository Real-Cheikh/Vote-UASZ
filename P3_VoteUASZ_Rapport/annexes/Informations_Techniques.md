# Informations Techniques et Spécifications d'Architecture — Vote UASZ (P3)

**Formation :** Licence 3 Informatique (L3 2I) — Université Assane Seck de Ziguinchor  
**Projet P3 :** Vote UASZ — Plateforme Électorale Universitaire Sécurisée  
**Auteurs :** Groupe P3 (Cheikh A. M. Ndao, Aida F. Mbengue, Pape M. Badji, Banel S. Dione, Maimouna Badji)  
**Enseignant Responsable :** M. Khalifa Gaye  

---

## 1. Architecture Logicielle et Choix Techniques

### 1.1 Modèle Découplé 3-Tiers
La plateforme adopte un découpage strict en trois couches indépendantes :
1. **Couche Présentation (Frontend) :** Application Web monopage (SPA) bâtie sous **Angular 21**, utilisant des composants autonomes (*Standalone Components*) et l'architecture réactive zoneless. La gestion graphique des résultats s'appuie sur **Chart.js 4**, et la réception temps réel des votes est assurée par un client **SockJS / STOMP**.
2. **Couche Métier et Contrôle d'Accès (Backend) :** API RESTful conçue sous **Spring Boot 3.3.5** et **Java 21 LTS**. Elle implémente une architecture en couches (Contrôleurs REST, Services métier transactionnels, Dépôts Spring Data JPA). La sécurité s'appuie sur **Spring Security 6** avec filtres JWT stateless et contrôle RBAC (*Role-Based Access Control*).
3. **Couche Persistance et Données :** Système relationnel **PostgreSQL 16.3** managé sous **Supabase Cloud**, structuré par des migrations de schéma incrémentales gérées par **Flyway**.

---

## 2. Matrice Cryptographique et Sécurité Applicative

| Vecteur de Sécurité | Technologie & Paramètres | Rôle & Justification Technique |
| :--- | :--- | :--- |
| **Hachage des Mots de Passe** | **Argon2id** (Mémoire : 64 Mo, Itérations : 3, Parallélisme : 1) | Protection anti-bruteforce maximale contre les attaques matérielles accélérées (GPU/ASIC), conforme aux recommandations ANSSI. |
| **Authentification par Jetons** | **JWT (JSON Web Token)** signé en HMAC-SHA256 | Validité courte du jeton d'accès (15 minutes) couplée à un jeton de rafraîchissement (24 heures) conservé de façon sécurisée. |
| **Protection de l'Isoloir (OTP)** | **HMAC-SHA256** (Validité : 300 s, Max : 3 tentatives) | Signature cryptographique du code OTP à 6 chiffres. Aucun code n'est stocké en clair en base. Cooldown de 60 s anti-bruteforce. |
| **Secret du Bulletin** | **Découplage architectural strict (Urne Aveugle)** | Aucune clé étrangère ni identifiant d'électeur n'est présent dans la table `Ballot`. Rapprochement mathématiquement impossible. |
| **Prévention du Double Vote** | **Émargement transactionnel atomique** | Table `VoteCredential` avec contrainte d'unicité `(election_id, user_id)`. Verrou de niveau base empêchant tout double émargement. |
| **Journal d'Audit Immuable** | **Hash-chaining SHA-256** | Chaque événement enregistre l'empreinte cryptographique de l'enregistrement précédent : `H_n = SHA256(Event_n || H_{n-1})`. |
| **Procès-Verbal Officiel** | **PDF scellé par empreinte SHA-256** | Génération via OpenPDF dès la clôture officielle du scrutin avec calcul de hash d'intégrité infalsifiable. |

---

## 3. Modélisation des Données & Migrations Flyway (V1 à V7)

Le schéma relationnel est versionné de manière incrémentale à travers 7 scripts de migration Flyway :

1. **`V1__create_initial_schema.sql` :**
   - Tables fondamentales : `users`, `roles`, `user_roles`, `elections`, `candidacies`, `ballots`, `vote_credentials`.
   - Création des contraintes d'intégrité et index primaires.
2. **`V2__seed_initial_data.sql` :**
   - Rôles institutionnels fondamentaux (`ROLE_SUPER_ADMIN_ELECTORAL`, `ROLE_COMMISSION_ELECTORALE`, `ROLE_CANDIDAT`, `ROLE_ELECTEUR`).
3. **`V3__colleges_and_complaints.sql` :**
   - Tables des collèges électoraux (`colleges`), rattachement académique (UFR, départements).
   - Module d'instruction contradictoire des contentieux électoraux (`complaints`).
4. **`V4__campaigns_and_documents.sql` :**
   - Table `campaigns` (professions de foi, programmes électoraux des candidats).
   - Table `candidacy_documents` (stockage sécurisé des métadonnées des pièces jointes PDF).
5. **`V5__otp_security_enhancements.sql` :**
   - Ajout des champs cryptographiques de hachage HMAC-SHA256 pour les codes OTP temporaires.
   - Compteur d'essais infructueux et horodatage de cooldown anti-bruteforce.
6. **`V6__audit_log_hash_chain.sql` :**
   - Table `audit_logs` avec champ `previous_hash` et `current_hash` pour le chaînage d'intégrité SHA-256.
7. **`V7__purge_demo_accounts.sql` :**
   - Neutralisation définitive des anciens comptes synthétiques de démonstration et sanctuarisation de la base de production.

---

## 4. Machine à États d'un Scrutin Universitaire

Le cycle de vie de chaque élection est contrôlé par une machine à états stricte côté serveur :

```
[DRAFT] (Brouillon initialisé par l'Administration)
   │
   ▼
[OPEN_FOR_CANDIDACIES] (Période d'appel à candidatures)
   │
   ▼
[VALIDATION_PERIOD] (Instruction des dossiers par la Commission Électorale)
   │
   ▼
[SCHEDULED] (Scrutin validé avec liste définitive des candidats)
   │
   ▼
[VOTING_OPEN] (Ouverture de l'isoloir électronique et émargement OTP)
   │
   ▼
[VOTING_CLOSED] (Clôture automatique du scrutin)
   │
   ▼
[PUBLISHED] (Dépouillement officiel, publication des résultats et PV PDF scellé)
   │
   ▼
[ARCHIVED] (Archivage sécurisé pour conservation historique)
```

---

## 5. Spécifications de Déploiement Infonuagique

- **Frontend (Vercel CDN) :**
  - Domaine actif : `https://vote-uasz-ojy5.vercel.app`
  - Routage SPA : `vercel.json` réécrivant toutes les requêtes vers `/index.html`.
  - Poids du bundle de production : 556 kB gzippé.
- **Backend API (Railway) :**
  - Domaine actif : `https://vote-uasz-production.up.railway.app`
  - Conteneur Docker : Linux Jammy multi-stage, JRE Eclipse Temurin 21.
  - HealthCheck Actuator : `/actuator/health`.
  - Flags JVM : `-XX:MaxRAMPercentage=75 -XX:+UseG1GC`.
- **Base de Données (Supabase PostgreSQL 16) :**
  - Moteur PostgreSQL 16.3 avec chiffrement des données au repos (AES-256).
  - Mode Session Pooler (port 5432) requis pour supporter les verrous DDL des migrations Flyway.
  - Pool HikariCP : `maximum-pool-size: 10`, `minimum-idle: 2`.
