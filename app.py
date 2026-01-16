import streamlit as st
from streamlit_option_menu import option_menu
from PIL import Image

# Configuration
st.set_page_config(page_title="Borice DOSSOU | Expert Portfolio", page_icon="🚀", layout="wide")

# --- CSS AVANCÉ : EFFETS & ANIMATIONS ---
st.markdown("""
    <style>
    /* Animation fluide des sections */
    .fade-in {
        animation: fadeIn 1.5s;
    }
    @keyframes fadeIn {
        0% { opacity: 0; }
        100% { opacity: 1; }
    }

    /* Effet Glassmorphism pour les cartes */
    .glass-card {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(10px);
        border-radius: 15px;
        padding: 25px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.1);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        margin-bottom: 20px;
    }
    
    .glass-card:hover {
        transform: translateY(-10px);
        box-shadow: 0 12px 40px 0 rgba(0, 123, 255, 0.2);
        border: 1px solid rgba(0, 123, 255, 0.4);
    }

    /* Style des titres d'expérience */
    .exp-title {
        color: #007bff;
        font-weight: bold;
        font-size: 1.2rem;
        margin-bottom: 0px;
    }
    .exp-company {
        color: #555;
        font-style: italic;
        font-size: 1rem;
    }
    
    /* Bouton Certificat Stylisé */
    .cert-button {
        display: inline-block;
        padding: 8px 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white !important;
        border-radius: 25px;
        text-decoration: none;
        font-weight: 500;
        font-size: 0.9rem;
        margin-top: 10px;
        transition: 0.3s;
    }
    .cert-button:hover {
        opacity: 0.9;
        transform: scale(1.05);
    }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (INFOS FIXES) ---
# with st.sidebar:
#     st.markdown('<div style="text-align: center;">', unsafe_allow_html=True)
#     try:
#         img = Image.open("Identity.jpg")
#         st.image(img, width=100)
#     except:
#         st.markdown("👤")
#     st.markdown('</div>', unsafe_allow_html=True)
    
#     st.markdown("<h2 style='text-align: center;'>Borice DOSSOU</h2>", unsafe_allow_html=True)
#     st.markdown("<p style='text-align: center;'>Data Scientist / Analyst</p>", unsafe_allow_html=True)
#     st.divider()
#     st.write("📍 Rennes, France")
#     st.write("📧 boricefiacredossou@gmail.com")
#     st.markdown("[🔗 LinkedIn](https://Linkedin.com/in/boricedossou)")
#     st.markdown("[🔗 GitHub](https://Github.com/borice229)")
#     st.divider()
#     st.write("🌍 **Langues**")
#     st.progress(100, text="Français")
#     st.progress(80, text="Anglais")

# --- PHOTO ---
# --- HEADER HORIZONTAL (Remplace la Sidebar) ---
st.markdown('<div class="hero-header">', unsafe_allow_html=True)
col_left, col_right = st.columns([2.5, 1])

with col_left:
    # On utilise des colonnes HTML/CSS pour un contrôle d'alignement plus fin
    sub_col1, sub_col2 = st.columns([1, 4])
    with sub_col1:
        try:
            img = Image.open("Identity.jpg")
            st.image(img, width=130)
        except:
            st.markdown("<h1 style='font-size:80px; margin:0;'>👤</h1>", unsafe_allow_html=True)
    with sub_col2:
        # Alignement vertical du texte
        st.markdown("<div style='padding-top: 10px;'>", unsafe_allow_html=True)
        st.markdown("<h1 style='margin:0; font-size: 2.5rem; color: #1E1E1E;'>Borice DOSSOU</h1>", unsafe_allow_html=True)
        st.markdown("<p style='font-size:1.4rem; color:#007bff; margin:0; font-weight:500;'>Data Scientist / Analyst</p>", unsafe_allow_html=True)
        st.markdown("<p style='margin-top:10px; color:#555;'>📍France</p>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

with col_right:
    # Alignement des contacts sur la droite
    st.markdown("""
    <div style="padding-top: 20px;">
        <div class="contact-grid">
            <div>boricefiacredossou@gmail.com 📧</div>
            <div>(+33) 745 628 050 📞</div>
            <div><a href="https://Linkedin.com/in/boricedossou" target="_blank">LinkedIn 🔗</a></div>
            <div><a href="https://Github.com/borice229" target="_blank">GitHub 🐙</a></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
st.markdown('</div>', unsafe_allow_html=True)

# --- BARRE DE NAVIGATION HORIZONTALE ---
selected = option_menu(
    menu_title=None,
    options=["Profil", "Expériences", "Projets", "Formations & Certifs"],
    icons=["person-badge", "briefcase", "code-slash", "mortarboard"],
    menu_icon="cast",
    default_index=0,
    orientation="horizontal",
    styles={
        "container": {"padding": "0!important", "background-color": "#fafafa"},
        "icon": {"color": "#007bff", "font-size": "20px"},
        "nav-link": {"font-size": "18px", "text-align": "left", "margin": "0px", "--hover-color": "#eee"},
        "nav-link-selected": {"background-color": "#007bff"},
    }
)

st.markdown('<div class="fade-in">', unsafe_allow_html=True)

# --- SECTION : PROFIL ---
if selected == "Profil":
    col1, col2 = st.columns([2, 1])
    with col1:
        st.header("À propos de moi")
        st.markdown("""
        Je suis un expert de la donnée en devenir, alliant une solide formation en **Mathématiques Appliquées** à une maîtrise des outils technologiques modernes. 
        
        Mon approche consiste à ne pas seulement "analyser", mais à **automatiser** et **prédire**. 
        Que ce soit via des pipelines ETL complexes ou des modèles de NLP, mon objectif est la création de valeur.
        """)
        st.subheader("Ma Stack")
        st.markdown("""
        - **Data Science:** Python (Scikit-learn, HuggingFace), R, LLMs.
        - **Data Engineering:** SQL, Talend, FastAPI, Databricks.
        - **BI:** Power BI, Tableau, Streamlit.
        """)
    with col2:
        st.info("💡 **Le saviez-vous ?** J'ai développé un agent IA capable d'automatiser la gestion des emails via n8n.")

# --- SECTION : EXPÉRIENCES ---
elif selected == "Expériences":
    st.header("Parcours Professionnel")
    
    exps = [
        {
            "titre": "Ingénieur Data",
            "entreprise": "Direction du Numérique, Rennes",
            "date": "09.2024 – 08.2025",
            "points": ["Conception de flux ETL via Talend", "Visualisation stratégique sur Power BI", "Optimisation des bases de données"]
        },
        {
            "titre": "Data Scientist",
            "entreprise": "CCI Morbihan, Vannes",
            "date": "02.2024 – 05.2024",
            "points": ["Fiabilisation des fichiers consulaires (R)", "Automatisation des processus ETL", "Analyse de données économiques"]
        },
        {
            "titre": "Chargé d’études statistiques",
            "entreprise": "BB Players, Paris",
            "date": "01.2023 – 07.2023",
            "points": ["Pilotage d'enquêtes", "Synthèse d'insights pour la direction", "Modélisation statistique"]
        },
        {
            "titre": "Statisticien",
            "entreprise": "SCE-Management, Bénin",
            "date": "07.2020 – 08.2022",
            "points": ["Analyse et exploitation des données logistiques", "Gestion des bases de données clients", "Conception d’outils Excel optimisés"]
        }
    ]

    # Création de la grille 2x2
    for i in range(0, len(exps), 2):
        cols = st.columns(2)  # Crée 2 colonnes pour chaque ligne
        
        # Élément de gauche (Index pair : 0, 2)
        with cols[0]:
            e = exps[i]
            st.markdown(f"""
            <div class="glass-card">
                <div class="exp-title">{e['titre']}</div>
                <div class="exp-company">{e['entreprise']} | {e['date']}</div>
                <ul style="margin-top:10px; font-size:0.95rem;">
                    {"".join([f"<li>{p}</li>" for p in e['points']])}
                </ul>
            </div>
            """, unsafe_allow_html=True)
            
        # Élément de droite (Index impair : 1, 3)
        with cols[1]:
            if i + 1 < len(exps): # Vérifie s'il y a un élément suivant
                e = exps[i+1]
                st.markdown(f"""
                <div class="glass-card">
                    <div class="exp-title">{e['titre']}</div>
                    <div class="exp-company">{e['entreprise']} | {e['date']}</div>
                    <ul style="margin-top:10px; font-size:0.95rem;">
                        {"".join([f"<li>{p}</li>" for p in e['points']])}
                    </ul>
                </div>
                """, unsafe_allow_html=True)

# --- SECTION : PROJETS ---
elif selected == "Projets":
    st.header("Réalisations")
    p1, p2, p3 = st.columns(3)
    
    projs = [
        ("🤖 IA Automatisation", "n8n + OpenAI", "https://github.com/borice229/n8n-automatisation-AI"),
        ("⚖️ NLP Juridique", "CamemBERT sur HuggingFace", "https://huggingface.co/spaces/229Borice/camembert_classifier_proces"),
        ("⚡ Prévision Elmy", "RandomForest (Energie)", "https://github.com/borice229/Challenge_data_Elmy"),
        ("🐕 Pet Insurance", "Pricing Model", "https://pet-insurance-pricing-model-1.onrender.com"),
        ("🎬 Movie Pipeline", "FastAPI & Streamlit", "https://bmoviesanalystics-by-borice-doss.streamlit.app/"),
        ("📊 BI Dashboard", "Talend & Power BI", "https://github.com/borice229/Business-Intelligence")
    ]
    
    cols = [p1, p2, p3]
    for i, (t, d, l) in enumerate(projs):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="glass-card" style="text-align: center;">
                <h4>{t}</h4>
                <p>{d}</p>
                <a href="{l}" target="_blank" style="color:#007bff; text-decoration:none; font-weight:bold;">Voir le projet →</a>
            </div>
            """, unsafe_allow_html=True)

# --- SECTION : FORMATIONS & CERTIFS ---
elif selected == "Formations & Certifs":
    c1, c2 = st.columns(2)
    
    with c1:
        st.header("Éducation")
        st.markdown("""
        <div class="glass-card"><b>Master Mathématiques Appliquées</b><br>UBS Vannes | 2023 - 2025</div>
        <div class="glass-card"><b>Licence MIASHS</b><br>Univ. Caen Normandie | 2022 - 2023</div>
        <div class="glass-card"><b>Licence Statistique</b><br>Univ. Abomey-Calavi | 2019 - 2020</div>
        """, unsafe_allow_html=True)
        
    with c2:
        st.header("Certifications")
        # Certif 1
        st.markdown(f"""
        <div class="glass-card">
            <b>SQL for Data Science</b><br>Coursera<br>
            <a class="cert-button" href="https://urls.fr/xximep" target="_blank">Voir le Diplôme</a>
        </div>
        """, unsafe_allow_html=True)
        # Certif 2
        st.markdown(f"""
        <div class="glass-card">
            <b>Azure Data Engineering</b><br>Udemy<br>
            <a class="cert-button" href="https://www.udemy.com/certificate/UC-2a432886-9145-4855-a48c-2210ecfbb31e/" target="_blank">Voir le Diplôme</a>
        </div>
        """, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)