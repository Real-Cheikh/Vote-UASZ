import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image, ImageDraw, ImageFont

os.makedirs("docs/uml", exist_ok=True)
os.makedirs("docs/screenshots", exist_ok=True)

# 1. Architecture Diagram
def create_architecture_diagram():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # Background title
    ax.text(6, 6.7, "ARCHITECTURE TECHNIQUE GLOBALE — VOTE UASZ", fontsize=14, fontweight='bold', ha='center', color='#0D47A1')
    ax.text(6, 6.4, "Déploiement Hybride Cloud & Sécurité de Bout en Bout", fontsize=10, style='italic', ha='center', color='#37474F')

    # Frontend block (Vercel)
    rect_front = patches.FancyBboxPatch((0.5, 3.8), 3.2, 2.3, boxstyle="round,pad=0.1", ec="#1976D2", fc="#E3F2FD", lw=2)
    ax.add_patch(rect_front)
    ax.text(2.1, 5.8, "FRONTEND SPA (Vercel)", fontsize=11, fontweight='bold', ha='center', color='#0D47A1')
    ax.text(2.1, 5.5, "URL: vote-uasz-ojy5.vercel.app", fontsize=8, ha='center', color='#1565C0')
    ax.text(0.7, 5.1, "• Angular 21.2 (Standalone & Signals)", fontsize=8.5, color='#263238')
    ax.text(0.7, 4.75, "• Mode Zoneless (ChangeDetection)", fontsize=8.5, color='#263238')
    ax.text(0.7, 4.4, "• Interceptors JWT & STOMP Client", fontsize=8.5, color='#263238')
    ax.text(0.7, 4.05, "• Responsive UI (Tailwind & Material)", fontsize=8.5, color='#263238')

    # Backend block (Railway)
    rect_back = patches.FancyBboxPatch((4.4, 3.2), 3.4, 2.9, boxstyle="round,pad=0.1", ec="#2E7D32", fc="#E8F5E9", lw=2)
    ax.add_patch(rect_back)
    ax.text(6.1, 5.8, "BACKEND API (Railway)", fontsize=11, fontweight='bold', ha='center', color='#1B5E20')
    ax.text(6.1, 5.5, "URL: vote-uasz-production.up.railway.app", fontsize=8, ha='center', color='#2E7D32')
    ax.text(4.6, 5.1, "• Spring Boot 3.3.5 / Java 21 LTS", fontsize=8.5, color='#263238')
    ax.text(4.6, 4.75, "• Spring Security + Argon2id + JJWT", fontsize=8.5, color='#263238')
    ax.text(4.6, 4.4, "• OTP HMAC-SHA256 & Urne Séparée", fontsize=8.5, color='#263238')
    ax.text(4.6, 4.05, "• OpenPDF (Scellement PV SHA-256)", fontsize=8.5, color='#263238')
    ax.text(4.6, 3.7, "• WebSocket Broker (/topic/results)", fontsize=8.5, color='#263238')
    ax.text(4.6, 3.35, "• Conteneur Temurin 21 JRE Jammy", fontsize=8.5, color='#263238')

    # Database block (Supabase)
    rect_db = patches.FancyBboxPatch((8.5, 3.8), 3.0, 2.3, boxstyle="round,pad=0.1", ec="#E65100", fc="#FFF3E0", lw=2)
    ax.add_patch(rect_db)
    ax.text(10.0, 5.8, "BASE DE DONNÉES (Supabase)", fontsize=11, fontweight='bold', ha='center', color='#BF360C')
    ax.text(10.0, 5.5, "PostgreSQL 16 Managé", fontsize=8, ha='center', color='#E65100')
    ax.text(8.7, 5.1, "• Migrations Flyway Immuables", fontsize=8.5, color='#263238')
    ax.text(8.7, 4.75, "• Découplage strict Électeur / Bulletin", fontsize=8.5, color='#263238')
    ax.text(8.7, 4.4, "• Journal d'Audit Chaîné SHA-256", fontsize=8.5, color='#263238')
    ax.text(8.7, 4.05, "• Connexions SSL Obligatoires", fontsize=8.5, color='#263238')

    # External Services block
    rect_ext = patches.FancyBboxPatch((4.4, 0.6), 3.4, 1.8, boxstyle="round,pad=0.1", ec="#5E35B1", fc="#EDE7F6", lw=2)
    ax.add_patch(rect_ext)
    ax.text(6.1, 2.1, "SERVICES EXTERNES & RESEAU", fontsize=10.5, fontweight='bold', ha='center', color='#4527A0')
    ax.text(4.6, 1.7, "• Serveur SMTP UASZ / Notification Mail", fontsize=8.5, color='#263238')
    ax.text(4.6, 1.35, "• GitHub Actions CI/CD (Build & Test)", fontsize=8.5, color='#263238')
    ax.text(4.6, 1.0, "• Client Web & Mobile (Navigateurs)", fontsize=8.5, color='#263238')

    # Connectors / Arrows
    # Front <-> Back
    ax.annotate("", xy=(4.4, 4.9), xytext=(3.7, 4.9), arrowprops=dict(arrowstyle="<->", color="#0D47A1", lw=2))
    ax.text(4.05, 5.1, "HTTPS / REST\n+ WSS STOMP", fontsize=7.5, fontweight='bold', ha='center', color="#0D47A1")

    # Back <-> DB
    ax.annotate("", xy=(8.5, 4.9), xytext=(7.8, 4.9), arrowprops=dict(arrowstyle="<->", color="#BF360C", lw=2))
    ax.text(8.15, 5.1, "JDBC HikariCP\nSSL (Port 5432)", fontsize=7.5, fontweight='bold', ha='center', color="#BF360C")

    # Back <-> External
    ax.annotate("", xy=(6.1, 2.4), xytext=(6.1, 3.2), arrowprops=dict(arrowstyle="<->", color="#4527A0", lw=2))
    ax.text(6.5, 2.8, "SMTP / Alerts", fontsize=7.5, ha='left', color="#4527A0")

    # Security banner
    rect_sec = patches.FancyBboxPatch((0.5, 0.6), 3.2, 1.8, boxstyle="round,pad=0.1", ec="#00695C", fc="#E0F2F1", lw=2)
    ax.add_patch(rect_sec)
    ax.text(2.1, 2.1, "GARANTIES CRYPTOGRAPHIQUES", fontsize=10, fontweight='bold', ha='center', color='#004D40')
    ax.text(0.7, 1.7, "✓ Secret absolu du suffrage (sans lien FK)", fontsize=8, color='#004D40')
    ax.text(0.7, 1.35, "✓ Unicité atomique (anti-double vote)", fontsize=8, color='#004D40')
    ax.text(0.7, 1.0, "✓ Récépissé vérifiable par hash SHA-256", fontsize=8, color='#004D40')

    # Testing & Quality banner
    rect_qual = patches.FancyBboxPatch((8.5, 0.6), 3.0, 1.8, boxstyle="round,pad=0.1", ec="#C2185B", fc="#FCE4EC", lw=2)
    ax.add_patch(rect_qual)
    ax.text(10.0, 2.1, "QUALITÉ & TESTS VALIDÉS", fontsize=10, fontweight='bold', ha='center', color='#880E4F')
    ax.text(8.7, 1.7, "✓ 48 tests Backend Spring Boot (100%)", fontsize=8, color='#880E4F')
    ax.text(8.7, 1.35, "✓ 23 tests Frontend Angular (Vitest)", fontsize=8, color='#880E4F')
    ax.text(8.7, 1.0, "✓ Rapport JaCoCo ~60% couverture", fontsize=8, color='#880E4F')

    plt.tight_layout()
    fig.savefig("docs/uml/architecture_diagram.png", dpi=200, bbox_inches='tight')
    plt.close()
    print("Architecture diagram created.")

# 2. Use Case Diagram
def create_use_case_diagram():
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')

    ax.text(6, 7.6, "DIAGRAMME DE CAS D'UTILISATION UML — VOTE UASZ", fontsize=13, fontweight='bold', ha='center', color='#0D47A1')

    # System boundary
    rect_sys = patches.FancyBboxPatch((3.0, 0.4), 6.0, 6.9, boxstyle="round,pad=0.2", ec="#455A64", fc="#FAFAFA", lw=1.5, ls="--")
    ax.add_patch(rect_sys)
    ax.text(6.0, 7.0, "Plateforme VoteUASZ", fontsize=11, fontweight='bold', ha='center', color='#37474F')

    # Actors Left
    # Super Admin
    ax.plot(1.2, 6.2, 'o', ms=16, color='#D32F2F', mfc='#FFCDD2', mec='#D32F2F', mew=2)
    ax.text(1.2, 5.5, "Super Admin\nÉlectoral", fontsize=9, fontweight='bold', ha='center', color='#B71C1C')

    # Commission
    ax.plot(1.2, 3.8, 'o', ms=16, color='#F57C00', mfc='#FFE0B2', mec='#F57C00', mew=2)
    ax.text(1.2, 3.1, "Commission\nÉlectorale", fontsize=9, fontweight='bold', ha='center', color='#E65100')

    # Actors Right
    # Candidat
    ax.plot(10.8, 5.6, 'o', ms=16, color='#7B1FA2', mfc='#E1BEE7', mec='#7B1FA2', mew=2)
    ax.text(10.8, 4.9, "Candidat\nUASZ", fontsize=9, fontweight='bold', ha='center', color='#4A148C')

    # Electeur
    ax.plot(10.8, 2.5, 'o', ms=16, color='#1976D2', mfc='#BBDEFB', mec='#1976D2', mew=2)
    ax.text(10.8, 1.8, "Électeur\nUASZ", fontsize=9, fontweight='bold', ha='center', color='#0D47A1')

    # Use cases
    cases = [
        # Admin
        (4.5, 6.4, "Gérer utilisateurs &\nComptes institutionnels", "#FFEBEE", "#C62828", 1.2, 5.8),
        (4.5, 5.5, "Gérer collèges électoraux\n& Règles de vote", "#FFEBEE", "#C62828", 1.2, 5.8),
        (4.5, 4.6, "Consulter journaux\nd'audit chaînés SHA-256", "#FFEBEE", "#C62828", 1.2, 5.8),

        # Commission
        (4.5, 3.7, "Créer & paramétrer\nles scrutins", "#FFF3E0", "#E65100", 1.2, 3.5),
        (4.5, 2.8, "Instruire & valider\nles candidatures", "#FFF3E0", "#E65100", 1.2, 3.5),
        (4.5, 1.9, "Dépouiller, publier résultats\n& Sceller PV PDF", "#FFF3E0", "#E65100", 1.2, 3.5),
        (4.5, 1.0, "Traiter les recours &\nContestations", "#FFF3E0", "#E65100", 1.2, 3.5),

        # Candidat
        (7.5, 5.8, "Déposer candidature &\nPièces justificatives", "#F3E5F5", "#6A1B9A", 10.8, 5.3),
        (7.5, 4.9, "Publier articles &\nProgramme de campagne", "#F3E5F5", "#6A1B9A", 10.8, 5.3),

        # Electeur
        (7.5, 3.8, "S'authentifier JWT &\nVérifier éligibilité", "#E3F2FD", "#1565C0", 10.8, 2.3),
        (7.5, 2.8, "Demander OTP (5 min) &\nÉmarger atomiquement", "#E3F2FD", "#1565C0", 10.8, 2.3),
        (7.5, 1.8, "Émettre vote anonyme &\nObtenir reçu SHA-256", "#E3F2FD", "#1565C0", 10.8, 2.3),
        (7.5, 0.9, "Suivre résultats live &\nDéposer réclamation", "#E3F2FD", "#1565C0", 10.8, 2.3),
    ]

    for x, y, text, fc, ec, ax_actor, ay_actor in cases:
        ellipse = patches.FancyBboxPatch((x-1.1, y-0.35), 2.2, 0.7, boxstyle="round,pad=0.08", ec=ec, fc=fc, lw=1.5)
        ax.add_patch(ellipse)
        ax.text(x, y, text, fontsize=7.5, ha='center', va='center', color=ec, fontweight='bold')
        # line from actor to use case
        ax.plot([ax_actor, x + (-1.1 if ax_actor < x else 1.1)], [ay_actor, y], color=ec, lw=1, alpha=0.6)

    plt.tight_layout()
    fig.savefig("docs/uml/use_case_diagram.png", dpi=200, bbox_inches='tight')
    plt.close()
    print("Use case diagram created.")

# 3. Class Diagram
def create_class_diagram():
    fig, ax = plt.subplots(figsize=(13, 8), dpi=200)
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 8.5)
    ax.axis('off')

    ax.text(6.5, 8.1, "DIAGRAMME DE CLASSES UML & MODÈLE ENTITÉ-RELATION — VOTE UASZ", fontsize=13, fontweight='bold', ha='center', color='#0D47A1')

    classes = [
        # (x, y, w, h, name, fields, bg, border)
        (0.5, 5.2, 2.6, 2.4, "User", [
            "+ Long id",
            "+ String email",
            "+ String passwordHash (Argon2id)",
            "+ String nom, prenom",
            "+ String numeroIdentification",
            "+ UserCategory categorie",
            "+ boolean actif, bloque",
            "+ boolean forcePasswordChange"
        ], "#E3F2FD", "#1565C0"),

        (3.6, 5.2, 2.6, 2.4, "College", [
            "+ Long id",
            "+ String code, nom",
            "+ String description",
            "+ String ufr, departement",
            "+ String niveau",
            "+ UserCategory categorie"
        ], "#E8F5E9", "#2E7D32"),

        (6.7, 5.2, 2.9, 2.4, "Election", [
            "+ Long id",
            "+ String titre, description",
            "+ ElectionType type",
            "+ OffsetDateTime dateOuverture",
            "+ OffsetDateTime dateCloture",
            "+ ElectionStatus statut",
            "+ boolean permettreVoteBlanc"
        ], "#FFF3E0", "#E65100"),

        (10.1, 5.2, 2.4, 2.4, "ElectionResult", [
            "+ Long id",
            "+ int inscritsTotal",
            "+ int votantsTotal",
            "+ int bulletinsValides",
            "+ int bulletinsBlancs",
            "+ double tauxParticipation",
            "+ String candidatsJson",
            "+ CountingStatus statut"
        ], "#FCE4EC", "#C2185B"),

        (0.5, 1.8, 2.6, 2.8, "EligibilityRecord", [
            "+ Long id",
            "+ Long userId",
            "+ Long electionId",
            "+ boolean eligible",
            "+ boolean aVote (ATOMIC)",
            "+ OffsetDateTime dateVote"
        ], "#EDE7F6", "#512DA8"),

        (3.6, 1.8, 2.6, 2.8, "Candidacy", [
            "+ Long id",
            "+ Long userId",
            "+ Long electionId",
            "+ String professionFoi",
            "+ String biographie",
            "+ CandidacyStatus statut",
            "+ String motifDecision"
        ], "#E0F2F1", "#00695C"),

        (6.7, 1.8, 2.9, 2.8, "Ballot (URNE ANONYME)", [
            "+ Long id",
            "+ Long electionId",
            "+ Long candidacyId (NULL si blanc)",
            "+ boolean estBlanc",
            "+ String recuVoteHash (SHA-256)",
            "+ OffsetDateTime dateDepot",
            "!! STRICTEMENT SANS USER_ID !!"
        ], "#FFFDE7", "#F57F17"),

        (10.1, 1.8, 2.4, 2.8, "AuditEvent", [
            "+ Long id",
            "+ String eventUuid",
            "+ OffsetDateTime horodatage",
            "+ String eventType",
            "+ String acteur",
            "+ String resultat",
            "+ String empreinteChaine (SHA-256)"
        ], "#ECEFF1", "#455A64"),
    ]

    for x, y, w, h, name, fields, bg, border in classes:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="square,pad=0", ec=border, fc=bg, lw=1.5)
        ax.add_patch(rect)
        # Header rect
        hdr = patches.Rectangle((x, y+h-0.45), w, 0.45, ec=border, fc=border, lw=1)
        ax.add_patch(hdr)
        ax.text(x+w/2, y+h-0.25, name, fontsize=8.5, fontweight='bold', ha='center', color='white')
        
        # Field lines
        for i, f in enumerate(fields):
            color = '#B71C1C' if 'STRICTEMENT' in f else '#263238'
            weight = 'bold' if 'STRICTEMENT' in f or 'ATOMIC' in f else 'normal'
            ax.text(x+0.1, y+h-0.75-(i*0.27), f, fontsize=7.2, color=color, fontweight=weight)

    # Relationship connectors
    # User -> Eligibility
    ax.annotate("1..*", xy=(1.8, 4.6), xytext=(1.8, 5.2), arrowprops=dict(arrowstyle="->", color="#1565C0", lw=1.5))
    # Election -> Eligibility
    ax.annotate("1..*", xy=(3.1, 3.8), xytext=(6.7, 5.5), arrowprops=dict(arrowstyle="->", color="#E65100", lw=1.5))
    # College -> Election
    ax.annotate("1..*", xy=(6.7, 6.4), xytext=(6.2, 6.4), arrowprops=dict(arrowstyle="->", color="#2E7D32", lw=1.5))
    # Election -> Ballot
    ax.annotate("1..*", xy=(8.1, 4.6), xytext=(8.1, 5.2), arrowprops=dict(arrowstyle="->", color="#F57F17", lw=1.5))
    # Election -> Result
    ax.annotate("1..1", xy=(10.1, 6.4), xytext=(9.6, 6.4), arrowprops=dict(arrowstyle="->", color="#C2185B", lw=1.5))
    # Candidacy -> Ballot
    ax.annotate("0..1", xy=(6.7, 3.0), xytext=(6.2, 3.0), arrowprops=dict(arrowstyle="->", color="#00695C", lw=1.5))

    # Note on secrecy
    ax.text(6.5, 0.6, "Note Fondamentale d'Anonymat : Aucune clé étrangère 'user_id' ne figure dans l'urne ('Ballot').\nL'émargement dans 'EligibilityRecord' et le dépôt dans 'Ballot' sont deux transactions rigoureusement décorrélées.", 
            fontsize=8.5, fontweight='bold', ha='center', color='#C62828', bbox=dict(boxstyle='round,pad=0.4', facecolor='#FFEBEE', edgecolor='#EF5350'))

    plt.tight_layout()
    fig.savefig("docs/uml/class_diagram.png", dpi=200, bbox_inches='tight')
    plt.close()
    print("Class diagram created.")

# 4. Sequence Diagram: Voting Workflow
def create_sequence_vote_diagram():
    fig, ax = plt.subplots(figsize=(12, 7.5), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis('off')

    ax.text(6, 9.6, "DIAGRAMME DE SÉQUENCE : PROTOCOLE DE VOTE ANONYME À DOUBLE BARRIÈRE", fontsize=12, fontweight='bold', ha='center', color='#0D47A1')

    actors = [
        (1.2, "Électeur UASZ\n(Navigateur)"),
        (3.8, "Frontend Angular\n(Isoloir)"),
        (6.5, "Backend API\n(Otp & Voting)"),
        (9.2, "Registre Éligibilité\n(a_vote)"),
        (11.2, "Urne Électronique\n(Ballots Anonymes)")
    ]

    for x, label in actors:
        ax.plot([x, x], [1.0, 8.8], color='#B0BEC5', lw=1.5, ls='--')
        rect = patches.FancyBboxPatch((x-0.9, 8.8), 1.8, 0.6, boxstyle="round,pad=0.1", ec="#37474F", fc="#ECEFF1", lw=1.5)
        ax.add_patch(rect)
        ax.text(x, 9.1, label, fontsize=8, fontweight='bold', ha='center', va='center', color='#263238')

    messages = [
        (8.2, 1.2, 3.8, "1. Demande accès à l'isoloir", "1", False),
        (7.7, 3.8, 6.5, "2. POST /api/v1/otp/generate {electionId}", "2", False),
        (7.2, 6.5, 9.2, "3. Vérifie éligibilité && a_vote == false", "3", False),
        (6.7, 6.5, 3.8, "4. 200 OK (OTP 6 chiffres envoyé par mail masqué)", "4", True),
        (6.2, 1.2, 3.8, "5. Saisie code OTP reçu", "5", False),
        (5.7, 3.8, 6.5, "6. POST /api/v1/voting/request-token {electionId, otp}", "6", False),
        (5.1, 6.5, 9.2, "7. UPDATE eligibility_records SET a_vote=true (ATOMIC)", "7", False),
        (4.6, 9.2, 6.5, "8. Succès émargement (ou 409 Anti-Double Vote si déjà voté)", "8", True),
        (4.1, 6.5, 3.8, "9. Émet Jeton de vote anonyme éphémère (VoteCredential)", "9", True),
        (3.5, 1.2, 3.8, "10. Choix candidat ou Vote Blanc dans l'isoloir", "10", False),
        (3.0, 3.8, 6.5, "11. POST /api/v1/voting/cast-ballot {voteToken, candidacyId}", "11", False),
        (2.4, 6.5, 11.2, "12. INSERT INTO ballots (sans user_id) + scellement", "12", False),
        (1.9, 6.5, 3.8, "13. 200 OK (Reçu de vote cryptographique SHA-256)", "13", True),
        (1.4, 3.8, 1.2, "14. Affichage confirmation & Téléchargement récépissé", "14", True)
    ]

    for y, x1, x2, text, num, is_ret in messages:
        ls = ':' if is_ret else '-'
        color = '#1565C0' if not is_ret else '#2E7D32'
        if "ATOMIC" in text or "Anti-Double" in text:
            color = '#C62828'
        if "sans user_id" in text:
            color = '#F57F17'
        ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=color, lw=1.5, ls=ls))
        mid_x = (x1 + x2) / 2
        ax.text(mid_x, y + 0.12, text, fontsize=7.5, ha='center', color=color, fontweight='bold')

    plt.tight_layout()
    fig.savefig("docs/uml/sequence_vote.png", dpi=200, bbox_inches='tight')
    plt.close()
    print("Sequence vote diagram created.")

# 4b. Sequence Diagram: Auth & Registration
def create_sequence_auth_diagram():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)
    ax.axis('off')

    ax.text(6, 8.6, "DIAGRAMME DE SÉQUENCE : INSCRIPTION & AUTHENTIFICATION SÉCURISÉE (JWT / ARGON2ID)", fontsize=11.5, fontweight='bold', ha='center', color='#0D47A1')

    actors = [
        (1.5, "Étudiant / Électeur\n(Navigateur)"),
        (4.5, "Frontend Angular\n(AuthService)"),
        (7.5, "AuthController &\nSecurityConfig"),
        (10.5, "UserService &\nPostgreSQL SGBD")
    ]

    for x, label in actors:
        ax.plot([x, x], [0.8, 7.8], color='#B0BEC5', lw=1.5, ls='--')
        rect = patches.FancyBboxPatch((x-1.0, 7.8), 2.0, 0.6, boxstyle="round,pad=0.1", ec="#37474F", fc="#ECEFF1", lw=1.5)
        ax.add_patch(rect)
        ax.text(x, 8.1, label, fontsize=8, fontweight='bold', ha='center', va='center', color='#263238')

    messages = [
        (7.2, 1.5, 4.5, "1. Saisie Formulaire (@zig.univ.sn / @uasz.sn)", False),
        (6.6, 4.5, 7.5, "2. POST /api/v1/auth/register {email, password, nom, numEtudiant}", False),
        (6.0, 7.5, 10.5, "3. Contrôle domaine institutionnel & Hachage Argon2id", False),
        (5.4, 10.5, 7.5, "4. Insertion User (actif=true, role=ROLE_ELECTEUR)", True),
        (4.8, 7.5, 4.5, "5. 201 Created (Message de succès)", True),
        (4.2, 1.5, 4.5, "6. Connexion avec email et mot de passe", False),
        (3.6, 4.5, 7.5, "7. POST /api/v1/auth/login {email, password}", False),
        (3.0, 7.5, 10.5, "8. Vérification Argon2id & Chargement rôles", False),
        (2.4, 7.5, 4.5, "9. 200 OK + JWT Bearer Token (TTL 15 min)", True),
        (1.8, 4.5, 1.5, "10. Stockage session sécurisée & Redirection Dashboard", True),
    ]

    for y, x1, x2, text, is_ret in messages:
        ls = ':' if is_ret else '-'
        color = '#1565C0' if not is_ret else '#2E7D32'
        ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=color, lw=1.5, ls=ls))
        mid_x = (x1 + x2) / 2
        ax.text(mid_x, y + 0.12, text, fontsize=7.5, ha='center', color=color, fontweight='bold')

    plt.tight_layout()
    fig.savefig("docs/uml/sequence_auth.png", dpi=200, bbox_inches='tight')
    plt.close()
    print("Sequence auth diagram created.")

# 4c. Sequence Diagram: Candidacy Application
def create_sequence_candidacy_diagram():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=200)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)
    ax.axis('off')

    ax.text(6, 8.6, "DIAGRAMME DE SÉQUENCE : DÉPÔT, INSTRUCTION & VALIDATION DE CANDIDATURE", fontsize=11.5, fontweight='bold', ha='center', color='#0D47A1')

    actors = [
        (1.2, "Candidat Étudiant\n(Navigateur)"),
        (4.2, "Frontend Angular\n(CandidacyComponent)"),
        (7.2, "CandidacyController\n& Service Backend"),
        (10.5, "Commission Électorale\n(Espace Instruction)")
    ]

    for x, label in actors:
        ax.plot([x, x], [0.8, 7.8], color='#B0BEC5', lw=1.5, ls='--')
        rect = patches.FancyBboxPatch((x-1.0, 7.8), 2.0, 0.6, boxstyle="round,pad=0.1", ec="#37474F", fc="#ECEFF1", lw=1.5)
        ax.add_patch(rect)
        ax.text(x, 8.1, label, fontsize=8, fontweight='bold', ha='center', va='center', color='#263238')

    messages = [
        (7.2, 1.2, 4.2, "1. Consultation scrutins en phase CANDIDACIES_OPEN", False),
        (6.6, 4.2, 7.2, "2. GET /api/v1/elections/candidacies-open", False),
        (6.0, 7.2, 4.2, "3. 200 OK (Liste scrutins ouverts avec règles d'éligibilité)", True),
        (5.4, 1.2, 4.2, "4. Saisie profession de foi + Pièces PDF (carte, casier)", False),
        (4.8, 4.2, 7.2, "5. POST /api/v1/candidacies (Multipart Form)", False),
        (4.2, 7.2, 10.5, "6. Notification nouvelle candidature (Statut: SUBMITTED)", True),
        (3.6, 10.5, 7.2, "7. Examen pièces & Avis collégial (VALIDATED / REJECTED)", False),
        (3.0, 7.2, 7.2, "8. UPDATE candidacies SET statut='VALIDATED' + Journal d'audit", False),
        (2.4, 7.2, 4.2, "9. Diffusion mise à jour candidature (WebSocket / REST)", True),
        (1.8, 4.2, 1.2, "10. Affichage statut officiel 'Candidature Validée'", True),
    ]

    for y, x1, x2, text, is_ret in messages:
        ls = ':' if is_ret else '-'
        color = '#6A1B9A' if not is_ret else '#2E7D32'
        if x1 == x2:
            # Self call
            ax.annotate("", xy=(x1, y-0.25), xytext=(x1+0.8, y), arrowprops=dict(arrowstyle="->", color=color, lw=1.5))
            ax.text(x1+0.9, y-0.1, text, fontsize=7.5, color=color, fontweight='bold')
        else:
            ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=color, lw=1.5, ls=ls))
            mid_x = (x1 + x2) / 2
            ax.text(mid_x, y + 0.12, text, fontsize=7.5, ha='center', color=color, fontweight='bold')

    plt.tight_layout()
    fig.savefig("docs/uml/sequence_candidacy.png", dpi=200, bbox_inches='tight')
    plt.close()
    print("Sequence candidacy diagram created.")

# 5. Mobile Mockup (Clean labels, no missing glyphs)
def create_mobile_mockup():
    fig, ax = plt.subplots(figsize=(5, 8.5), dpi=200)
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 9)
    ax.axis('off')

    # Phone outline (iPhone / 375px ratio)
    phone_bg = patches.FancyBboxPatch((0.4, 0.4), 4.2, 8.2, boxstyle="round,pad=0.2", ec="#263238", fc="#FFFFFF", lw=4)
    ax.add_patch(phone_bg)

    # Top notch / speaker
    ax.plot([2.2, 2.8], [8.4, 8.4], color='#37474F', lw=3)
    ax.plot(2.0, 8.4, 'o', ms=4, color='#37474F')

    # Mobile Screen area (375x812 proportion)
    screen = patches.Rectangle((0.6, 0.8), 3.8, 7.3, ec="#CFD8DC", fc="#F8FAFC", lw=1)
    ax.add_patch(screen)

    # Header bar
    hdr = patches.Rectangle((0.6, 7.4), 3.8, 0.7, ec="#0D47A1", fc="#0D47A1", lw=0)
    ax.add_patch(hdr)
    ax.text(0.9, 7.75, "Vote UASZ", fontsize=11, fontweight='bold', color='white', va='center')
    ax.text(4.0, 7.75, "[MENU]", fontsize=9, fontweight='bold', color='white', va='center', ha='right')

    # Banner election
    banner = patches.FancyBboxPatch((0.8, 6.4), 3.4, 0.8, boxstyle="round,pad=0.08", ec="#2E7D32", fc="#E8F5E9", lw=1)
    ax.add_patch(banner)
    ax.text(2.5, 6.9, "Election Delegues UFR S&T 2026", fontsize=8, fontweight='bold', color='#1B5E20', ha='center')
    ax.text(2.5, 6.6, "Scrutin Ouvert - Cloture dans 4h 15m", fontsize=7, color='#2E7D32', ha='center')

    # Candidate 1 Card
    c1 = patches.FancyBboxPatch((0.8, 5.0), 3.4, 1.2, boxstyle="round,pad=0.08", ec="#1976D2", fc="#FFFFFF", lw=1.5)
    ax.add_patch(c1)
    ax.plot(1.2, 5.6, 'o', ms=18, color='#90CAF9')
    ax.text(1.2, 5.6, "C1", fontsize=9, ha='center', va='center', fontweight='bold', color='#0D47A1')
    ax.text(1.6, 5.85, "Liste 1 : Avenir Etudiant UASZ", fontsize=8, fontweight='bold', color='#0D47A1')
    ax.text(1.6, 5.55, "Candidat : Cheikh Abdou M. Ndao", fontsize=7.2, color='#37474F')
    ax.text(1.6, 5.25, "Licence 3 Informatique", fontsize=6.8, style='italic', color='#546E7A')
    btn1 = patches.FancyBboxPatch((3.4, 5.2), 0.65, 0.4, boxstyle="round,pad=0.04", ec="#1565C0", fc="#1565C0")
    ax.add_patch(btn1)
    ax.text(3.72, 5.4, "Choisir", fontsize=6.5, color='white', fontweight='bold', ha='center', va='center')

    # Candidate 2 Card
    c2 = patches.FancyBboxPatch((0.8, 3.6), 3.4, 1.2, boxstyle="round,pad=0.08", ec="#CFD8DC", fc="#FFFFFF", lw=1)
    ax.add_patch(c2)
    ax.plot(1.2, 4.2, 'o', ms=18, color='#FFE082')
    ax.text(1.2, 4.2, "C2", fontsize=9, ha='center', va='center', fontweight='bold', color='#E65100')
    ax.text(1.6, 4.45, "Liste 2 : Solidarite & Progres", fontsize=8, fontweight='bold', color='#263238')
    ax.text(1.6, 4.15, "Candidat : Fatou K. Dieme", fontsize=7.2, color='#37474F')
    ax.text(1.6, 3.85, "Master 1 Mathematiques", fontsize=6.8, style='italic', color='#546E7A')
    btn2 = patches.FancyBboxPatch((3.4, 3.8), 0.65, 0.4, boxstyle="round,pad=0.04", ec="#CFD8DC", fc="#ECEFF1")
    ax.add_patch(btn2)
    ax.text(3.72, 4.0, "Choisir", fontsize=6.5, color='#37474F', fontweight='bold', ha='center', va='center')

    # OTP Security Callout
    otp_box = patches.FancyBboxPatch((0.8, 2.1), 3.4, 1.3, boxstyle="round,pad=0.08", ec="#FFA000", fc="#FFF8E1", lw=1)
    ax.add_patch(otp_box)
    ax.text(2.5, 3.1, "[SECURITE] ISOLOIR NUMERIQUE MOBILE", fontsize=7.5, fontweight='bold', color='#FF8F00', ha='center')
    ax.text(2.5, 2.75, "Validation OTP requise avant scellement du bulletin.", fontsize=6.8, color='#37474F', ha='center')
    ax.text(2.5, 2.45, "Empreinte SHA-256 generee immediatement.", fontsize=6.8, color='#37474F', ha='center')
    ax.text(2.5, 2.2, "Affichage optimise 360-375 px (iOS / Android).", fontsize=6.5, style='italic', color='#5D4037', ha='center')

    # Bottom navigation
    bnav = patches.Rectangle((0.6, 0.8), 3.8, 0.6, ec="#B0BEC5", fc="#FFFFFF", lw=0.5)
    ax.add_patch(bnav)
    ax.text(1.2, 1.1, "Scrutins", fontsize=7, ha='center', color='#0D47A1', fontweight='bold')
    ax.text(2.5, 1.1, "Resultats", fontsize=7, ha='center', color='#78909C')
    ax.text(3.8, 1.1, "Profil", fontsize=7, ha='center', color='#78909C')

    # Home bar
    ax.plot([2.1, 2.9], [0.6, 0.6], color='#B0BEC5', lw=2.5)

    ax.text(2.5, 0.1, "Capture Mobile Responsive (360-375 px) - Vote UASZ", fontsize=8.5, fontweight='bold', ha='center', color='#0D47A1')

    plt.tight_layout()
    fig.savefig("docs/screenshots/screen_mobile_375px.png", dpi=200, bbox_inches='tight')
    plt.close()
    print("Mobile mockup created.")

if __name__ == "__main__":
    create_architecture_diagram()
    create_use_case_diagram()
    create_class_diagram()
    create_sequence_auth_diagram()
    create_sequence_candidacy_diagram()
    create_sequence_vote_diagram()
    create_mobile_mockup()
    print("All assets successfully generated.")
