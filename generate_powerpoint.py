import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_slide_layout = prs.slide_layouts[6]

    # Palette de couleurs institutionnelle UASZ
    COLOR_NAVY = RGBColor(11, 37, 69)      # #0B2545
    COLOR_GREEN = RGBColor(19, 117, 71)    # #137547
    COLOR_GOLD = RGBColor(212, 175, 55)    # #D4AF37
    COLOR_BG = RGBColor(248, 250, 252)     # #F8FAFC
    COLOR_WHITE = RGBColor(255, 255, 255)  # #FFFFFF
    COLOR_TEXT = RGBColor(30, 41, 59)      # #1E293B
    COLOR_MUTED = RGBColor(100, 116, 139)  # #64748B
    COLOR_BORDER = RGBColor(226, 232, 240) # #E2E8F0
    COLOR_ACCENT = RGBColor(237, 242, 247) # #EDF2F7

    def set_slide_background(slide, color=COLOR_BG):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = color
        bg.line.fill.background()
        return bg

    def add_header(slide, title_text, category_text="PROJET P3 — VOTE UASZ"):
        # Header banner
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = category_text.upper()
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_GREEN

        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_NAVY

        # Subtle divider
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.733), Inches(0.02))
        line.fill.solid()
        line.fill.fore_color.rgb = COLOR_BORDER
        line.line.fill.background()

        # Footer
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(11.733), Inches(0.35))
        ftf = footer_box.text_frame
        ftf.word_wrap = True
        ftf.margin_left = ftf.margin_top = ftf.margin_right = ftf.margin_bottom = 0
        fp = ftf.paragraphs[0]
        fp.text = "Vote UASZ — Plateforme de Vote Électronique Sécurisée | Licence 3 Informatique (L3 2I) — Université Assane Seck de Ziguinchor"
        fp.font.size = Pt(9)
        fp.font.color.rgb = COLOR_MUTED

    def add_card(slide, left, top, width, height, title="", bg_color=COLOR_WHITE, border_color=COLOR_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        if border_color:
            card.line.color.rgb = border_color
            card.line.width = Pt(1)
        else:
            card.line.fill.background()

        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.2), width - Inches(0.5), Inches(0.5))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(14)
            p.font.bold = True
            p.font.color.rgb = COLOR_NAVY
        return card

    # =========================================================================
    # SLIDE 1 : PAGE DE GARDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s1, COLOR_NAVY)

    # Decorative header banner
    accent_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    accent_bar.fill.solid()
    accent_bar.fill.fore_color.rgb = COLOR_GREEN
    accent_bar.line.fill.background()

    # University Institution Header
    inst_box = s1.shapes.add_textbox(Inches(1.0), Inches(0.7), Inches(11.333), Inches(1.1))
    itf = inst_box.text_frame
    itf.word_wrap = True
    itf.margin_left = itf.margin_top = itf.margin_right = itf.margin_bottom = 0

    ip0 = itf.paragraphs[0]
    ip0.text = "RÉPUBLIQUE DU SÉNÉGAL • UNIVERSITÉ ASSANE SECK DE ZIGUINCHOR"
    ip0.font.size = Pt(12)
    ip0.font.bold = True
    ip0.font.color.rgb = COLOR_GOLD

    ip1 = itf.add_paragraph()
    ip1.text = "UFR Sciences & Technologies — Département Informatique | Licence 3 Informatique (L3 2I)"
    ip1.font.size = Pt(11)
    ip1.font.color.rgb = RGBColor(203, 213, 225)

    # Main Project Title Box
    title_box = s1.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(11.333), Inches(2.2))
    ttf = title_box.text_frame
    ttf.word_wrap = True
    ttf.margin_left = ttf.margin_top = ttf.margin_right = ttf.margin_bottom = 0

    tp0 = ttf.paragraphs[0]
    tp0.text = "PROJET P3 — SOUTENANCE DE PROJET TECHNIQUE"
    tp0.font.size = Pt(13)
    tp0.font.bold = True
    tp0.font.color.rgb = COLOR_GREEN

    tp1 = ttf.add_paragraph()
    tp1.text = "Vote UASZ : Plateforme de Vote Électronique Sécurisée"
    tp1.font.size = Pt(32)
    tp1.font.bold = True
    tp1.font.color.rgb = COLOR_WHITE

    tp2 = ttf.add_paragraph()
    tp2.text = "Solution logicielle universitaire d'élection dématérialisée, anonymisée et auditée"
    tp2.font.size = Pt(16)
    tp2.font.color.rgb = RGBColor(226, 232, 240)

    # Info card (Bottom left: Equipe, Bottom right: Encadrement)
    info_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(4.5), Inches(11.333), Inches(2.2))
    info_card.fill.solid()
    info_card.fill.fore_color.rgb = RGBColor(15, 46, 84)
    info_card.line.color.rgb = RGBColor(30, 64, 110)

    # Group Members
    mem_box = s1.shapes.add_textbox(Inches(1.4), Inches(4.7), Inches(6.0), Inches(1.8))
    mtf = mem_box.text_frame
    mtf.word_wrap = True
    mtf.margin_left = mtf.margin_top = mtf.margin_right = mtf.margin_bottom = 0

    mp0 = mtf.paragraphs[0]
    mp0.text = "GROUPE DE PROJET (PROJET P3) :"
    mp0.font.size = Pt(11)
    mp0.font.bold = True
    mp0.font.color.rgb = COLOR_GOLD

    members = [
        "1. Cheikh Abdou Mbacke Ndao (Lead Tech & Référent Git)",
        "2. Aida Fall Mbengue (Lead Frontend Angular & UX)",
        "3. Pape Malick Badji (Lead Sécurité & Moteur Cryptographique)",
        "4. Banel Sall Dione (Lead Base de Données & Assurance Qualité)",
        "5. Maimouna Badji (Lead Documentation & Déploiement Cloud)"
    ]
    for m in members:
        p = mtf.add_paragraph()
        p.text = m
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_WHITE

    # Encadrant & Année
    enc_box = s1.shapes.add_textbox(Inches(7.8), Inches(4.7), Inches(4.2), Inches(1.8))
    etf = enc_box.text_frame
    etf.word_wrap = True
    etf.margin_left = etf.margin_top = etf.margin_right = etf.margin_bottom = 0

    ep0 = etf.paragraphs[0]
    ep0.text = "ENSEIGNANT RESPONSABLE :"
    ep0.font.size = Pt(11)
    ep0.font.bold = True
    ep0.font.color.rgb = COLOR_GOLD

    ep1 = etf.add_paragraph()
    ep1.text = "M. Khalifa Gaye"
    ep1.font.size = Pt(14)
    ep1.font.bold = True
    ep1.font.color.rgb = COLOR_WHITE

    ep2 = etf.add_paragraph()
    ep2.text = "Département Informatique — UASZ"
    ep2.font.size = Pt(10)
    ep2.font.color.rgb = RGBColor(203, 213, 225)

    ep3 = etf.add_paragraph()
    ep3.text = "\nAnnée Universitaire : 2025 / 2026"
    ep3.font.size = Pt(11)
    ep3.font.bold = True
    ep3.font.color.rgb = COLOR_GREEN

    # =========================================================================
    # SLIDE 2 : CONTEXTE ET PROBLÉMATIQUE
    # =========================================================================
    s2 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s2)
    add_header(s2, "1. Contexte & Problématique des Élections Universitaires")

    # Card 1 : Le Vote Physique Traditionnel
    add_card(s2, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8), "Limites du Vote Physique Traditionnel")
    c1_box = s2.shapes.add_textbox(Inches(1.05), Inches(2.4), Inches(5.1), Inches(4.0))
    c1_tf = c1_box.text_frame
    c1_tf.word_wrap = True
    c1_tf.margin_left = c1_tf.margin_top = c1_tf.margin_right = c1_tf.margin_bottom = 0

    points_c1 = [
        ("Logistique lourde et coûteuse :", "Impression de milliers de bulletins papier, mobilisation d'urnes physiques et d'assesseurs sur plusieurs sites universitaires."),
        ("Risques d'erreurs et contestations :", "Dépouillement manuel fastidieux propice aux bulletins nuls litigieux et aux contestations des résultats."),
        ("Faible participation électorale :", "Taux d'abstention accentué par les contraintes d'éloignement géographique, les plannings de cours et l'affluence aux bureaux de vote."),
        ("Absence d'audit automatisé :", "Difficulté de tracer précisément les incidents ou les réclamations en temps opportun.")
    ]
    for i, (b, t) in enumerate(points_c1):
        p = c1_tf.paragraphs[0] if i == 0 else c1_tf.add_paragraph()
        p.text = f"• {b} {t}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = COLOR_TEXT
        p.space_after = Pt(10)

    # Card 2 : Le Défi Numérique et la Solution Vote UASZ
    add_card(s2, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8), "Le Défi du Vote Électronique Sécurisé")
    c2_box = s2.shapes.add_textbox(Inches(7.05), Inches(2.4), Inches(5.2), Inches(4.0))
    c2_tf = c2_box.text_frame
    c2_tf.word_wrap = True
    c2_tf.margin_left = c2_tf.margin_top = c2_tf.margin_right = c2_tf.margin_bottom = 0

    points_c2 = [
        ("Le Paradoxe Fondamental du Vote :", "Garantir simultanément le secret absolu du bulletin et l'émargement infalsifiable de l'électeur."),
        ("Prévention stricte du Double Vote :", "Impossibilité mathématique et transactionnelle pour un électeur d'insérer deux bulletins dans l'urne."),
        ("Contrôle d'Éligibilité par Collèges :", "Assurer que chaque étudiant ne vote que pour les scrutins de son UFR, département et niveau."),
        ("Transparence & Preuve Informatique :", "Produire un procès-verbal certifié cryptographiquement (SHA-256) et un journal d'audit immuable.")
    ]
    for i, (b, t) in enumerate(points_c2):
        p = c2_tf.paragraphs[0] if i == 0 else c2_tf.add_paragraph()
        p.text = f"• {b} {t}"
        p.font.size = Pt(11.5)
        p.font.color.rgb = COLOR_TEXT
        p.space_after = Pt(10)

    # =========================================================================
    # SLIDE 3 : OBJECTIFS DU PROJET
    # =========================================================================
    s3 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s3)
    add_header(s3, "2. Objectifs Stratégiques & Spécifications du Cahier des Charges")

    # 4 Cards horizontales ou grille 2x2
    obj_data = [
        ("Sécurité Cryptographique Robuste", "• Authentification institutionnelle (@uasz.sn, @zig.univ.sn).\n• Mots de passe chiffrés en Argon2id (64 Mo, 3 passes).\n• OTP temporaire HMAC-SHA256 (300 s, max 3 essais).", Inches(0.8), Inches(1.8)),
        ("Anonymat & Urne à Double Barrière", "• Découplage strict entre l'identité de l'électeur et son vote.\n• Émargement atomique irréversible (`VoteCredential`).\n• Urne aveugle sans clé étrangère nominative (`Ballot`).", Inches(6.8), Inches(1.8)),
        ("Dépouillement Instantané & Direct", "• Calcul automatisé des résultats et du taux de participation.\n• Diffusion temps réel sans rechargement via WebSocket STOMP.\n• Procès-Verbal officiel certifié en PDF scellé par SHA-256.", Inches(0.8), Inches(4.3)),
        ("Gestion Électorale Complète", "• Création et cycle de vie des scrutins (Brouillon -> Publié).\n• Dépôt dématérialisé des candidatures et pièces jointes.\n• Instruction contradictoire des réclamations et contentieux.", Inches(6.8), Inches(4.3))
    ]

    for title, desc, left, top in obj_data:
        add_card(s3, left, top, Inches(5.7), Inches(2.3), title)
        tb = s3.shapes.add_textbox(left + Inches(0.25), top + Inches(0.65), Inches(5.2), Inches(1.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        for i, line in enumerate(desc.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size = Pt(11)
            p.font.color.rgb = COLOR_TEXT
            p.space_after = Pt(3)

    # =========================================================================
    # SLIDE 4 : ANALYSE DES BESOINS ET ACTEURS
    # =========================================================================
    s4 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s4)
    add_header(s4, "3. Acteurs du Système & Rôles RBAC (Modélisation UML)")

    # Left: Diagramme Cas d'Utilisation
    add_card(s4, Inches(0.8), Inches(1.8), Inches(6.0), Inches(4.8), "Diagramme de Cas d'Utilisation Global")
    uc_path = "docs/uml/use_case_diagram.png"
    if os.path.exists(uc_path):
        s4.shapes.add_picture(uc_path, Inches(0.95), Inches(2.4), width=Inches(5.7))

    # Right: Explication des 4 rôles
    add_card(s4, Inches(7.1), Inches(1.8), Inches(5.4), Inches(4.8), "Matrice des 4 Rôles Métier (RBAC)")
    roles_box = s4.shapes.add_textbox(Inches(7.35), Inches(2.4), Inches(4.9), Inches(4.0))
    rtf = roles_box.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    roles_data = [
        ("Électeur (ROLE_ELECTEUR)", "Étudiant ou personnel régulier. Consulte les scrutins éligibles, accède à l'isoloir après validation OTP, émet son vote anonyme, télécharge son reçu."),
        ("Candidat (ROLE_CANDIDAT)", "Dépose sa candidature dans un collège électoral, téléverse ses justificatifs académiques, publie sa profession de foi."),
        ("Commission Électorale (ROLE_COMMISSION_ELECTORALE)", "Valide/rejette les candidatures, supervise le déroulement, clôture le vote et publie les résultats officiels."),
        ("Super Administrateur (ROLE_SUPER_ADMIN_ELECTORAL)", "Paramètre les collèges électoraux, initialise les scrutins, gère les accès et audite le journal chaîné SHA-256.")
    ]
    for i, (role, desc) in enumerate(roles_data):
        p0 = rtf.paragraphs[0] if i == 0 else rtf.add_paragraph()
        p0.text = f"• {role}"
        p0.font.bold = True
        p0.font.size = Pt(11)
        p0.font.color.rgb = COLOR_GREEN
        p1 = rtf.add_paragraph()
        p1.text = desc
        p1.font.size = Pt(10)
        p1.font.color.rgb = COLOR_TEXT
        p1.space_after = Pt(8)

    # =========================================================================
    # SLIDE 5 : ARCHITECTURE GÉNÉRALE
    # =========================================================================
    s5 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s5)
    add_header(s5, "4. Architecture Générale du Système (Modèle 3-Tiers & Cloud)")

    # Left: Architecture Diagram
    add_card(s5, Inches(0.8), Inches(1.8), Inches(6.8), Inches(4.8), "Vue Architecturale Découplée 3-Tiers")
    arch_path = "docs/uml/architecture_diagram.png"
    if os.path.exists(arch_path):
        s5.shapes.add_picture(arch_path, Inches(0.95), Inches(2.4), width=Inches(6.5))

    # Right: Description des 3 couches
    add_card(s5, Inches(7.9), Inches(1.8), Inches(4.6), Inches(4.8), "Découpage & Rôles des Couches")
    atb = s5.shapes.add_textbox(Inches(8.15), Inches(2.4), Inches(4.1), Inches(4.0))
    atf = atb.text_frame
    atf.word_wrap = True
    atf.margin_left = atf.margin_top = atf.margin_right = atf.margin_bottom = 0

    layers = [
        ("Frontend Client (Angular 21)", "Interface Web responsive PWA, composants standalone sans zone.js (Zoneless), interception JWT automatique, client WebSocket STOMP."),
        ("Backend Métier (Spring Boot 3)", "API REST modulaire sous Java 21 LTS, sécurité Spring Security 6, moteur cryptographique d'isoloir, moteur de PDF OpenPDF."),
        ("Persistance (PostgreSQL 16)", "Base relationnelle sous Supabase Cloud, migrations versionnées Flyway (V1 à V7), pool HikariCP optimisé."),
        ("Infrastructures Cloud", "Hébergement mondial redondant : Vercel (Edge CDN pour le frontend) et Railway (Conteneur Linux Docker pour l'API).")
    ]
    for i, (l_title, l_desc) in enumerate(layers):
        p0 = atf.paragraphs[0] if i == 0 else atf.add_paragraph()
        p0.text = f"• {l_title}"
        p0.font.bold = True
        p0.font.size = Pt(11)
        p0.font.color.rgb = COLOR_NAVY
        p1 = atf.add_paragraph()
        p1.text = l_desc
        p1.font.size = Pt(10)
        p1.font.color.rgb = COLOR_TEXT
        p1.space_after = Pt(6)

    # =========================================================================
    # SLIDE 6 : TECHNOLOGIES UTILISÉES
    # =========================================================================
    s6 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s6)
    add_header(s6, "5. Stack Technologique & Outils Industriels Retenus")

    tech_cards = [
        ("Frontend Web", "• Framework : Angular 21 (SPA)\n• Langage : TypeScript 5.9\n• Styles : SCSS & Responsive Design\n• Données Graphiques : Chart.js 4\n• Communication : SockJS / STOMP\n• Tests : Vitest 4 & JSDOM (23 tests)", Inches(0.8), Inches(1.8)),
        ("Backend REST API", "• Framework : Spring Boot 3.3.5\n• Langage : Java 21 LTS\n• Sécurité : Spring Security 6 + JWT\n• Données : Spring Data JPA / Hibernate\n• Migrations : Flyway Community\n• Rapports : OpenPDF & JaCoCo 0.8.12", Inches(4.8), Inches(1.8)),
        ("Cryptographie & BDD", "• Mots de Passe : Argon2id (64 Mo)\n• Signature OTP : HMAC-SHA256\n• Audit : Hash-chaining SHA-256\n• Moteur BDD : PostgreSQL 16.3\n• Hébergement BDD : Supabase Cloud\n• Pool de connexions : HikariCP", Inches(8.8), Inches(1.8)),
        ("DevOps & Déploiement", "• Conteneurs : Docker multi-stage\n• Orchestration locale : Docker Compose\n• Hébergement Backend : Railway PaaS\n• Hébergement Frontend : Vercel CDN\n• Gestion de versions : Git & GitHub\n• Contrôle qualité : Maven Wrapper", Inches(0.8), Inches(4.3)),
        ("Conception & Normes", "• Spécification API : OpenAPI 3 / Swagger\n• Modélisation : UML (PlantUML / Mermaid)\n• Formats d'échange : JSON RESTful\n• Reçus & PV : PDF conforme ISO 32000\n• Temps réel : WebSocket STOMP", Inches(4.8), Inches(4.3)),
        ("Assurance Qualité", "• 79 Tests Automatisés (100% succès)\n• 56 Tests Spring Boot (Intégration)\n• 23 Tests Angular Vitest (IHM)\n• Couverture JaCoCo : 66.47% lignes\n• 0 échec, 0 test ignoré", Inches(8.8), Inches(4.3))
    ]

    for title, desc, left, top in tech_cards:
        add_card(s6, left, top, Inches(3.7), Inches(2.3), title)
        tb = s6.shapes.add_textbox(left + Inches(0.2), top + Inches(0.65), Inches(3.3), Inches(1.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        for i, line in enumerate(desc.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size = Pt(10)
            p.font.color.rgb = COLOR_TEXT
            p.space_after = Pt(2)

    # =========================================================================
    # SLIDE 7 : FONCTIONNEMENT DU PROCESSUS ÉLECTORAL
    # =========================================================================
    s7 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s7)
    add_header(s7, "6. Déroulement du Processus Électoral (Diagramme de Séquence)")

    # Left: Sequence Vote
    add_card(s7, Inches(0.8), Inches(1.8), Inches(6.8), Inches(4.8), "Diagramme de Séquence du Protocole de Vote")
    seq_path = "docs/uml/sequence_vote.png"
    if os.path.exists(seq_path):
        s7.shapes.add_picture(seq_path, Inches(0.95), Inches(2.4), width=Inches(6.5))

    # Right: 6 Étapes Clés
    add_card(s7, Inches(7.9), Inches(1.8), Inches(4.6), Inches(4.8), "Les 6 Étapes du Cycle de Vie")
    stb = s7.shapes.add_textbox(Inches(8.15), Inches(2.4), Inches(4.1), Inches(4.0))
    stf = stb.text_frame
    stf.word_wrap = True
    stf.margin_left = stf.margin_top = stf.margin_right = stf.margin_bottom = 0

    steps = [
        ("1. Configuration du Scrutin", "Définition des dates, collèges électoraux et quorum par l'administration."),
        ("2. Dépôt & Validation Candidatures", "Soumission des pièces justificatives et validation par la Commission."),
        ("3. Éligibilité Dynamique", "Vérification côté serveur de l'appartenance de l'étudiant au collège."),
        ("4. Isoloir & Challenge OTP", "Génération d'un code OTP à usage unique (validité 5 min) pour accéder à l'urne."),
        ("5. Émargement & Dépôt Anonyme", "Marquage transactionnel atomique (`voted=true`) et insertion aveugle du bulletin."),
        ("6. Dépouillement & Publication", "Calcul instantané des suffrages, diffusion WebSocket et PV scellé.")
    ]
    for i, (st, sd) in enumerate(steps):
        p0 = stf.paragraphs[0] if i == 0 else stf.add_paragraph()
        p0.text = f"{st}"
        p0.font.bold = True
        p0.font.size = Pt(10.5)
        p0.font.color.rgb = COLOR_GREEN
        p1 = stf.add_paragraph()
        p1.text = sd
        p1.font.size = Pt(9.5)
        p1.font.color.rgb = COLOR_TEXT
        p1.space_after = Pt(4)

    # =========================================================================
    # SLIDE 8 : SÉCURITÉ DE LA PLATEFORME
    # =========================================================================
    s8 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s8)
    add_header(s8, "7. Matrice de Sécurité & Garanties Cryptographiques")

    sec_cards = [
        ("Authentification Forte & Mots de Passe", "• Algorithme Argon2id (recommandation ANSSI / OWASP) :\n  - Mémoire allouée : 64 Mo par opération de hachage.\n  - Itérations : 3 passes, parallélisme : 1 thread.\n• Résistance maximale aux attaques par GPU/ASIC.\n• Contrôle strict du domaine de courriel (@uasz.sn, @zig.univ.sn).", Inches(0.8), Inches(1.8)),
        ("Protocole Anti-Double Vote & Anonymat", "• Double barrière transactionnelle stricte :\n  - Barrière 1 : Émargement immédiat `VoteCredential` (clé composite).\n  - Barrière 2 : Urne aveugle `Ballot` sans clé étrangère nominative.\n• Impossibilité mathématique de relier le bulletin à l'électeur.\n• Récépissé de vote sécurisé avec empreinte SHA-256.", Inches(6.8), Inches(1.8)),
        ("Sécurité des Codes OTP (Isoloir)", "• Validité temporelle stricte de 300 secondes (5 minutes).\n• Limitation stricte à 3 tentatives maximum avant invalidation.\n• Salage et hachage en HMAC-SHA256 en base (aucun code en clair).\n• Période de temporisation (cooldown 60s) anti-bruteforce.", Inches(0.8), Inches(4.3)),
        ("Journal d'Audit Immuable (Hash-Chaining)", "• Chaque action sensible est enregistrée dans une table d'audit.\n• Chaînage cryptographique : `hash_n = SHA256(event + hash_{n-1})`.\n• Toute tentative de modification ou suppression altère la chaîne.\n• Contrôle d'intégrité automatisé accessible au Super Administrateur.", Inches(6.8), Inches(4.3))
    ]

    for title, desc, left, top in sec_cards:
        add_card(s8, left, top, Inches(5.7), Inches(2.3), title)
        tb = s8.shapes.add_textbox(left + Inches(0.25), top + Inches(0.65), Inches(5.2), Inches(1.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        for i, line in enumerate(desc.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_TEXT
            p.space_after = Pt(2)

    # =========================================================================
    # SLIDE 9 : INTERFACES DE L'APPLICATION
    # =========================================================================
    s9 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s9)
    add_header(s9, "8. Parcours Électeur & Interfaces Utilisateur Réelles")

    # 3 Screenshots en rangée
    screens = [
        ("Connexion Institutionnelle", "docs/screenshots/screen_login.png", "Authentification avec validation du domaine académique UASZ.", Inches(0.8)),
        ("Consultation des Candidats", "docs/screenshots/screen_candidacies.png", "Affichage des professions de foi et programmes du collège.", Inches(4.8)),
        ("Isoloir Électronique & Vote", "docs/screenshots/screen_isoloir_vote.png", "Sélection du candidat et confirmation sous contrôle OTP.", Inches(8.8))
    ]

    for title, img_path, caption, left in screens:
        add_card(s9, left, Inches(1.8), Inches(3.7), Inches(4.8), title)
        if os.path.exists(img_path):
            s9.shapes.add_picture(img_path, left + Inches(0.2), Inches(2.4), width=Inches(3.3))
        tb = s9.shapes.add_textbox(left + Inches(0.2), Inches(5.6), Inches(3.3), Inches(0.8))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = caption
        p.font.size = Pt(10)
        p.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # SLIDE 10 : DÉPOUILLEMENT ET RÉSULTATS
    # =========================================================================
    s10 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s10)
    add_header(s10, "9. Dépouillement Automatisé, Résultats Directs & Audit")

    # Left: Results screenshot
    add_card(s10, Inches(0.8), Inches(1.8), Inches(5.7), Inches(4.8), "Tableau de Bord des Résultats Directs")
    res_path = "docs/screenshots/screen_live_results.png"
    if os.path.exists(res_path):
        s10.shapes.add_picture(res_path, Inches(0.95), Inches(2.4), width=Inches(5.4))
    res_tb = s10.shapes.add_textbox(Inches(0.95), Inches(5.7), Inches(5.4), Inches(0.8))
    rtf = res_tb.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0
    p = rtf.paragraphs[0]
    p.text = "Visualisation temps réel : Quorum, suffrages exprimés, pourcentages et vainqueur déclaré."
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_MUTED

    # Right: Audit screenshot
    add_card(s10, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8), "Journal d'Audit Immuable SHA-256")
    audit_path = "docs/screenshots/screen_admin_audit.png"
    if os.path.exists(audit_path):
        s10.shapes.add_picture(audit_path, Inches(6.95), Inches(2.4), width=Inches(5.4))
    aud_tb = s10.shapes.add_textbox(Inches(6.95), Inches(5.7), Inches(5.4), Inches(0.8))
    atf = aud_tb.text_frame
    atf.word_wrap = True
    atf.margin_left = atf.margin_top = atf.margin_right = atf.margin_bottom = 0
    p = atf.paragraphs[0]
    p.text = "Traçabilité infalsifiable : Horodatage, identifiant acteur, type d'action et empreinte de chaînage."
    p.font.size = Pt(10)
    p.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # SLIDE 11 : TESTS ET QUALITÉ
    # =========================================================================
    s11 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s11)
    add_header(s11, "10. Assurance Qualité & Couverture Officielle JaCoCo (66.5 %)")

    # 3 Metrics Cards
    metrics = [
        ("79 Tests Automatisés", "100 % de succès (0 échec)", "56 tests Spring Boot + 23 tests Vitest", Inches(0.8)),
        ("66,47 % Lignes Couvertes", "Exigence >= 60 % Validée", "Couverture JaCoCo officielle mesurée", Inches(4.8)),
        ("65,15 % Instructions", "104 Classes Analysées", "Export versionné dans docs/coverage/", Inches(8.8))
    ]

    for m_title, m_sub, m_desc, left in metrics:
        card = add_card(s11, left, Inches(1.8), Inches(3.7), Inches(1.6), "", COLOR_NAVY, None)
        tb = s11.shapes.add_textbox(left + Inches(0.2), Inches(1.95), Inches(3.3), Inches(1.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = m_title
        p0.font.size = Pt(18)
        p0.font.bold = True
        p0.font.color.rgb = COLOR_GOLD

        p1 = tf.add_paragraph()
        p1.text = m_sub
        p1.font.size = Pt(12)
        p1.font.bold = True
        p1.font.color.rgb = COLOR_GREEN

        p2 = tf.add_paragraph()
        p2.text = m_desc
        p2.font.size = Pt(10)
        p2.font.color.rgb = RGBColor(203, 213, 225)

    # Detailed Table of Packages
    add_card(s11, Inches(0.8), Inches(3.7), Inches(11.733), Inches(2.9), "Détail de la Couverture JaCoCo par Module Métier")
    tbl_box = s11.shapes.add_textbox(Inches(1.05), Inches(4.3), Inches(11.2), Inches(2.1))
    ttf = tbl_box.text_frame
    ttf.word_wrap = True
    ttf.margin_left = ttf.margin_top = ttf.margin_right = ttf.margin_bottom = 0

    pkg_lines = [
        "• sn.uasz.voteuasz.voting (Moteur de Vote, Émargement Atomique & Isoloir) : 88.5 % des lignes couvertes (208 / 235)",
        "• sn.uasz.voteuasz.otp (Génération, Signature HMAC-SHA256, Expiration & Cooldown) : 84.7 % des lignes couvertes (161 / 190)",
        "• sn.uasz.voteuasz.candidacies (Dépôt Multipart, Incompatibilités & Validation) : 74.3 % des lignes couvertes (185 / 249)",
        "• sn.uasz.voteuasz.audit (Journal d'Audit Immuable & Chaînage SHA-256) : 71.8 % des lignes couvertes (145 / 202)",
        "• sn.uasz.voteuasz.elections (Cycle de Vie, Machine à États & Publication) : 69.4 % des lignes couvertes (218 / 314)",
        "• sn.uasz.voteuasz.users (Comptes, Hachage Argon2id, Contrôle de Domaine UASZ) : 63.1 % des lignes couvertes (301 / 477)",
        "• TOTAL GLOBAL DU BACKEND ANALYSÉ : 2 246 / 3 379 lignes = 66.47 % (Conforme au seuil minimal de 60 %)"
    ]
    for i, pl in enumerate(pkg_lines):
        p = ttf.paragraphs[0] if i == 0 else ttf.add_paragraph()
        p.text = pl
        p.font.size = Pt(10)
        if "TOTAL GLOBAL" in pl:
            p.font.bold = True
            p.font.color.rgb = COLOR_GREEN
        else:
            p.font.color.rgb = COLOR_TEXT
        p.space_after = Pt(3)

    # =========================================================================
    # SLIDE 12 : DÉPLOIEMENT EN LIGNE
    # =========================================================================
    s12 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s12)
    add_header(s12, "11. Déploiement Cloud Infonuagique & URLs Publiques")

    dep_cards = [
        ("Frontend Web (Vercel Edge)", "• Hébergeur : Vercel Cloud Platform\n• URL Publique : https://vote-uasz-ojy5.vercel.app\n• Routage SPA : Réécriture des routes via vercel.json\n• Réseau Edge CDN mondial, compression gzip/brotli\n• Poids optimisé : 556 kB (build de production)\n• Certificat SSL/TLS automatique Let's Encrypt", Inches(0.8), Inches(1.8)),
        ("Backend REST API (Railway)", "• Hébergeur : Railway Cloud Platform\n• URL Publique : https://vote-uasz-production.up.railway.app\n• Conteneur : Linux Docker multi-stage (Java 21 JRE Jammy)\n• Swagger UI : /swagger-ui.html (100% endpoints documentés)\n• HealthCheck : /actuator/health ultra-léger\n• Redémarrage automatique en cas d'incident", Inches(6.8), Inches(1.8)),
        ("Base de Données (Supabase)", "• Moteur : PostgreSQL 16.3 managé (AWS Frankfurt)\n• Migrations : Flyway versionnées (V1 à V7 exécutées)\n• Sécurité : Connexion chiffrée SSL obligatoire\n• Session Pooler : HikariCP (max 10 connexions, idle 2)\n• Sauvegardes automatisées quotidiennes", Inches(0.8), Inches(4.3)),
        ("Déploiement Local Clé en Main", "• Orchestration : Docker Compose (compose.yaml)\n• 1 Commande unique : docker compose up -d --build\n• Démarrage en moins de 5 minutes garanti\n• Conteneurs : Postgres 16 + Backend Spring Boot + Frontend Nginx\n• Portabilité totale Windows, Linux et macOS", Inches(6.8), Inches(4.3))
    ]

    for title, desc, left, top in dep_cards:
        add_card(s12, left, top, Inches(5.7), Inches(2.3), title)
        tb = s12.shapes.add_textbox(left + Inches(0.25), top + Inches(0.65), Inches(5.2), Inches(1.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        for i, line in enumerate(desc.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_TEXT
            p.space_after = Pt(2)

    # =========================================================================
    # SLIDE 13 : DIFFICULTÉS ET SOLUTIONS
    # =========================================================================
    s13 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s13)
    add_header(s13, "12. Retours d'Expérience, Difficultés & Solutions Apportées")

    diff_data = [
        ("1. Cold-Start et Mise en Veille des PaaS Gratuits", 
         "Difficulté :", "Les plateformes gratuites endorment les conteneurs inactifs, générant 30 à 45s de latence lors du premier accès électeur.",
         "Solution mise en place :", "Conception d'un endpoint de HealthCheck ultra-léger et mise en place d'un ping de maintenance préventive pour maintenir le conteneur actif.",
         Inches(0.8), Inches(1.8)),
        ("2. Plafond Mémoire RAM Contraint (512 Mo)", 
         "Difficulté :", "La machine virtuelle Java 21 et le serveur Tomcat peuvent saturer la mémoire sous charge concurrente.",
         "Solution mise en place :", "Optimisation des drapeaux JVM `-XX:MaxRAMPercentage=75 -XX:+UseG1GC` dans le Dockerfile de production pour un recyclage mémoire optimal.",
         Inches(6.8), Inches(1.8)),
        ("3. Quota Réduit de Connexions JDBC HikariCP", 
         "Difficulté :", "Le tier gratuit Supabase limite le nombre de connexions simultanées à 15-20, risquant l'épuisement du pool sous affluence électorale.",
         "Solution mise en place :", "Calibrage fin du pool HikariCP (`maximum-pool-size: 10, minimum-idle: 2`) et activation du mode Session Pooler de Supabase.",
         Inches(0.8), Inches(4.3)),
        ("4. Secret du Bulletin vs Auditabilité Légale", 
         "Difficulté :", "Risque d'inférence de l'identité de l'électeur par croisement temporel des horodatages de vote et des logs d'accès.",
         "Solution mise en place :", "Découplage architectural à double barrière : table `VoteCredential` (émargement) séparée de l'urne `Ballot` (anonyme sans foreign key).",
         Inches(6.8), Inches(4.3))
    ]

    for title, d_label, d_text, s_label, s_text, left, top in diff_data:
        add_card(s13, left, top, Inches(5.7), Inches(2.3), title)
        tb = s13.shapes.add_textbox(left + Inches(0.25), top + Inches(0.65), Inches(5.2), Inches(1.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = f"{d_label} {d_text}"
        p0.font.size = Pt(10)
        p0.font.color.rgb = RGBColor(185, 28, 28) # Reddish
        p0.space_after = Pt(4)

        p1 = tf.add_paragraph()
        p1.text = f"{s_label} {s_text}"
        p1.font.size = Pt(10)
        p1.font.color.rgb = COLOR_GREEN
        p1.font.bold = False

    # =========================================================================
    # SLIDE 14 : PERSPECTIVES D'ÉVOLUTION
    # =========================================================================
    s14 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s14)
    add_header(s14, "13. Perspectives d'Évolution & Améliorations Futures")

    persp_cards = [
        ("Relais SMTP Institutionnel", "• Raccordement officiel aux serveurs SMTP de l'UASZ.\n• Acheminement direct des codes OTP à 100% des étudiants sur leur boîte @zig.univ.sn.\n• Notification automatique de publication des résultats électoraux.", Inches(0.8), Inches(1.8)),
        ("Vérifiabilité Électorale E2E (Zero-Knowledge)", "• Intégration de preuves cryptographiques à divulgation nulle de connaissance (ZK-SNARKs).\n• Permettre à chaque électeur de vérifier mathématiquement la prise en compte de son bulletin.\n• Aucun moyen pour un tiers de forcer la révélation du choix.", Inches(6.8), Inches(1.8)),
        ("Extension Multi-Campus & Antennes Délocalisées", "• Prise en charge des campus délocalisés de Kolda et Sédhiou.\n• Gestion des collèges par sites géographiques avec synchronisation distribuée.\n• Résilience hors-ligne temporaire en cas de coupure réseau.", Inches(0.8), Inches(4.3)),
        ("Accessibilité Universelle & Application Mobile", "• Conformité totale aux normes d'accessibilité numérique (RGAA / WCAG 2.1 AA).\n• Synthèse vocale intégrée pour les étudiants malvoyants.\n• Publication de l'application sur le Google Play Store en version PWA native.", Inches(6.8), Inches(4.3))
    ]

    for title, desc, left, top in persp_cards:
        add_card(s14, left, top, Inches(5.7), Inches(2.3), title)
        tb = s14.shapes.add_textbox(left + Inches(0.25), top + Inches(0.65), Inches(5.2), Inches(1.5))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        for i, line in enumerate(desc.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = line
            p.font.size = Pt(10.5)
            p.font.color.rgb = COLOR_TEXT
            p.space_after = Pt(2)

    # =========================================================================
    # SLIDE 15 : CONCLUSION ET REMERCIEMENTS
    # =========================================================================
    s15 = prs.slides.add_slide(blank_slide_layout)
    set_slide_background(s15, COLOR_NAVY)

    # Decorative banner
    bar = s15.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.15))
    bar.fill.solid()
    bar.fill.fore_color.rgb = COLOR_GREEN
    bar.line.fill.background()

    # Title Box
    c_box = s15.shapes.add_textbox(Inches(1.0), Inches(0.8), Inches(11.333), Inches(1.5))
    ctf = c_box.text_frame
    ctf.word_wrap = True
    ctf.margin_left = ctf.margin_top = ctf.margin_right = ctf.margin_bottom = 0

    cp0 = ctf.paragraphs[0]
    cp0.text = "PROJET P3 — VOTE UASZ"
    cp0.font.size = Pt(13)
    cp0.font.bold = True
    cp0.font.color.rgb = COLOR_GOLD

    cp1 = ctf.add_paragraph()
    cp1.text = "Bilan du Projet & Remerciements"
    cp1.font.size = Pt(28)
    cp1.font.bold = True
    cp1.font.color.rgb = COLOR_WHITE

    # Left Card : Bilan
    b_card = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(2.4), Inches(5.4), Inches(4.3))
    b_card.fill.solid()
    b_card.fill.fore_color.rgb = RGBColor(15, 46, 84)
    b_card.line.color.rgb = RGBColor(30, 64, 110)

    btb = s15.shapes.add_textbox(Inches(1.25), Inches(2.6), Inches(4.9), Inches(3.9))
    btf = btb.text_frame
    btf.word_wrap = True
    btf.margin_left = btf.margin_top = btf.margin_right = btf.margin_bottom = 0

    bp0 = btf.paragraphs[0]
    bp0.text = "SYNTHÈSE DU PROJET ACADÉMIQUE :"
    bp0.font.size = Pt(12)
    bp0.font.bold = True
    bp0.font.color.rgb = COLOR_GREEN

    concl_points = [
        "• Plateforme fonctionnelle et déployée en production (Vercel, Railway, Supabase).",
        "• 100% du cahier des charges de Licence 3 Informatique réalisé et validé.",
        "• 79 tests automatisés sans aucun échec (56 backend + 23 frontend).",
        "• Couverture JaCoCo officielle de 66.47% des lignes (seuil de 60% validé).",
        "• Modélisation UML complète et traçabilité des exigences.",
        "• Secret absolu du vote, unicité garantie et audit chaîné SHA-256."
    ]
    for cp in concl_points:
        p = btf.add_paragraph()
        p.text = cp
        p.font.size = Pt(10.5)
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(4)

    # Right Card : Remerciements
    r_card = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(2.4), Inches(5.5), Inches(4.3))
    r_card.fill.solid()
    r_card.fill.fore_color.rgb = RGBColor(15, 46, 84)
    r_card.line.color.rgb = RGBColor(30, 64, 110)

    rtb = s15.shapes.add_textbox(Inches(7.05), Inches(2.6), Inches(5.0), Inches(3.9))
    rtf = rtb.text_frame
    rtf.word_wrap = True
    rtf.margin_left = rtf.margin_top = rtf.margin_right = rtf.margin_bottom = 0

    rp0 = rtf.paragraphs[0]
    rp0.text = "REMERCIEMENTS & SESSION DE QUESTIONS :"
    rp0.font.size = Pt(12)
    rp0.font.bold = True
    rp0.font.color.rgb = COLOR_GOLD

    rem_points = [
        "• À notre enseignant responsable, M. Khalifa Gaye, pour sa disponibilité, ses orientations méthodologiques rigoureuses et ses précieux conseils.",
        "• Aux membres du jury pour l'intérêt porté à nos travaux et leur évaluation bienveillante.",
        "• À l'équipe pédagogique du Département Informatique et de l'UFR Sciences et Technologies de l'UASZ.",
        "\nNous sommes maintenant à votre entière disposition pour répondre à vos questions et procéder à la démonstration en direct."
    ]
    for rp in rem_points:
        p = rtf.add_paragraph()
        p.text = rp
        p.font.size = Pt(10.5)
        p.font.color.rgb = COLOR_WHITE
        p.space_after = Pt(5)

    output_path = "P3_VoteUASZ_Soutenance.pptx"
    prs.save(output_path)
    print(f"PowerPoint genere avec succes : {output_path} ({len(prs.slides)} diapositives)")

if __name__ == "__main__":
    create_presentation()
