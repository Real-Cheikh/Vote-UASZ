# Documentation et Spécification OpenAPI 3.0 — Vote UASZ (P3)

**Projet P3 :** Vote UASZ — Plateforme de Vote Électronique Sécurisée  
**Université Assane Seck de Ziguinchor (UASZ)** — L3 2I Informatique  
**Enseignant Responsable :** M. Khalifa Gaye  

---

## 1. Vue d'Ensemble du Contrat d'API

Cette annexe contient la spécification formelle **OpenAPI 3.0** intégrale de l'API REST Vote UASZ.

- **Fichier de spécification brute :** [`openapi_spec.json`](./openapi_spec.json) (409 Ko, 100 % des endpoints et modèles documentés).
- **Interface Swagger UI en Ligne :** [https://vote-uasz-production.up.railway.app/api/v1/swagger-ui.html](https://vote-uasz-production.up.railway.app/api/v1/swagger-ui.html)
- **Interface Swagger UI en Local :** [http://localhost:8080/api/v1/swagger-ui.html](http://localhost:8080/api/v1/swagger-ui.html)
- **Flux JSON brut en ligne :** [https://vote-uasz-production.up.railway.app/api/v1/v3/api-docs](https://vote-uasz-production.up.railway.app/api/v1/v3/api-docs)

---

## 2. Organisation Modulaire des Endpoints REST

L'API est organisée en 9 contrôleurs métiers principaux :

### 1. Authentification & Sessions (`/api/v1/auth/**`)
- `POST /register` : Inscription d'un nouvel électeur avec contrôle strict du nom de domaine (`@uasz.sn` ou `@zig.univ.sn`).
- `POST /login` : Authentification (vérification Argon2id) et délivrance des tokens JWT (Access + Refresh).
- `POST /refresh` : Renouvellement transparent du jeton d'accès sans ressaisie du mot de passe.
- `GET /me` : Consultation du profil utilisateur et de ses privilèges RBAC.

### 2. Collèges Électoraux (`/api/v1/colleges/**`)
- `GET /` : Liste des collèges électoraux configurés (UFR, départements, cycles).
- `POST /` : Création d'un collège électoral (`ROLE_SUPER_ADMIN_ELECTORAL`).
- `PUT /{id}` / `DELETE /{id}` : Mise à jour et suppression sécurisée.

### 3. Gestion des Scrutins (`/api/v1/elections/**`)
- `GET /` : Liste des scrutins accessibles selon l'éligibilité de l'utilisateur connecté.
- `GET /{id}` : Détails d'un scrutin (dates, règles, statut de la machine à états).
- `POST /` : Création d'un nouveau scrutin électoral.
- `PUT /{id}/publish` : Publication officielle du scrutin pour l'ouverture des candidatures.
- `PUT /{id}/open-voting` / `close-voting` : Transition du cycle de vote.

### 4. Candidatures & Justificatifs (`/api/v1/candidacies/**`)
- `POST /` : Dépôt d'un dossier de candidature (multipart avec justificatifs PDF/images).
- `GET /election/{id}` : Liste des candidats validés pour un scrutin.
- `PUT /{id}/validate` : Validation officielle d'une candidature (`ROLE_COMMISSION_ELECTORALE`).
- `PUT /{id}/reject` : Rejet motivé d'une candidature non conforme.

### 5. Isoloir Électronique & Vote (`/api/v1/voting/**`)
- `POST /issue-otp` : Émission d'un code OTP sécurisé (validité 300 s, signature HMAC-SHA256).
- `POST /cast` : Dépôt du bulletin aveugle dans l'urne (`Ballot`) et émargement atomique irréversible (`VoteCredential`).
- `GET /check/{electionId}` : Vérification du statut d'émargement de l'électeur connecté sans révéler son choix.

### 6. Dépouillement & Résultats (`/api/v1/results/**`)
- `GET /election/{id}` : Consultation des résultats officiels consolidés (après clôture).
- `GET /election/{id}/live` : Endpoint temps réel relayé sur le WebSocket STOMP (`/topic/results/{id}`).

### 7. Rapports & Procès-Verbaux PDF (`/api/v1/reports/**`)
- `GET /election/{id}/pv` : Téléchargement du Procès-Verbal officiel scellé par l'empreinte SHA-256.

### 8. Contentieux & Réclamations (`/api/v1/complaints/**`)
- `POST /` : Dépôt d'un recours électoral par un électeur ou un candidat.
- `GET /` : Consultation et instruction contradictoire des dossiers par la Commission.

### 9. Journal d'Audit Immuable (`/api/v1/audit/**`)
- `GET /logs` : Consultation du registre d'audit avec vérification du chaînage cryptographique SHA-256.
