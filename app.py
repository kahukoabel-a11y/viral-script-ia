import streamlit as st
import time

# --- 1. CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="ViralScript AI | Premium",
    page_icon="⚡",
    layout="wide"
)

# --- 2. LE DESIGN "ULTRA-PRO" (CSS CUSTOM) ---
st.markdown("""
    <style>
    /* Importation d'une police élégante */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;700&display=swap');
    
    html, body, [class*="st-"] {
        font-family: 'Inter', sans-serif;
    }

    /* Fond dégradé sombre */
    .stApp {
        background: radial-gradient(circle at top right, #1e293b, #0f172a);
    }

    /* Style des conteneurs (Glassmorphism) */
    .glass-card {
        background: rgba(255, 255, 255, 0.03);
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        padding: 25px;
        backdrop-filter: blur(10px);
        margin-bottom: 20px;
    }

    /* Bouton de génération stylisé */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        font-weight: bold;
        border-radius: 12px;
        width: 100%;
        transition: all 0.3s ease;
    }

    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 20px rgba(99, 102, 241, 0.3);
    }

    /* Titres colorés */
    h1, h2, h3 {
        background: linear-gradient(to right, #818cf8, #e879f9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 700;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. GESTION DES CRÉDITS ---
if 'credits' not in st.session_state:
    st.session_state.credits = 3

# --- 4. INTERFACE PRINCIPALE ---
st.markdown("⚡ **VIRALSCRIPT AI** — *Version 2.0*")
st.title("Créez du contenu qui explose")

col1, col2 = st.columns([1, 1.2], gap="large")

with col1:
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    st.subheader("💡 Votre Idée")
    
    sujet = st.text_area("Quel est le thème de votre vidéo ?", placeholder="Ex: Pourquoi les riches n'achètent pas de montres chères...", height=120)
    
    c1, c2 = st.columns(2)
    with c1:
        audience = st.selectbox("Audience", ["Grand public", "Business", "Jeunes / Étudiants"])
    with c2:
        energie = st.select_slider("Énergie", ["Douce", "Rapide", "Extrême"])
    
    st.markdown(f"🔋 Crédits restants : **{st.session_state.credits}/3**")
    
    # LOGIQUE DU BOUTON
    if st.session_state.credits > 0:
        if st.button("✨ GÉNÉRER LE SCRIPT"):
            if sujet:
                st.session_state.credits -= 1
                with st.spinner("L'IA analyse le hook le plus viral..."):
                    time.sleep(2)
                    st.session_state.dernier_script = sujet
                st.rerun()
            else:
                st.error("Dites-moi de quoi doit parler la vidéo !")
    else:
        # --- BOUTON DE PAIEMENT STRIPE AMÉLIORÉ ---
        url_stripe = "https://buy.stripe.com/test_cNiaEQ9Z411OgWA17dcEw00" # <-- N'oublie pas ton lien ici
        st.markdown(f"""
            <div style="background: rgba(239, 68, 68, 0.1); border: 1px solid #ef4444; padding: 15px; border-radius: 12px; text-align: center;">
                <p style="color: #ef4444; font-weight: bold; margin-bottom: 10px;">Plus de crédits disponibles</p>
                <a href="{url_stripe}" target="_blank" style="text-decoration: none;">
                    <button style="background: #22c55e; color: white; border: none; padding: 12px 20px; border-radius: 8px; font-weight: bold; width: 100%; cursor: pointer;">
                        🔓 DÉBLOQUER TOUT (19€)
                    </button>
                </a>
            </div>
        """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    if 'dernier_script' in st.session_state and st.session_state.credits < 3:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.subheader("📝 Script Stratégique")
        
        # Affichage structuré
        st.markdown(f"### 🎯 Hook (Accroche)")
        st.success(f"**'Arrête ! Est-ce que tu savais que {st.session_state.dernier_script} est en train de ruiner tes chances de réussir ?'**")
        
        st.markdown("### 🎬 Scénario")
        st.write("1. **Transition :** Swipe vers le haut avec un texte 'LE SECRET'.")
        st.write(f"2. **Explication :** Montre 3 points clés sur {st.session_state.dernier_script}.")
        st.write("3. **Appel à l'action :** 'Si tu veux la méthode complète, le lien est dans ma bio.'")
        
        st.markdown("---")
        st.caption("🚀 Conseil : Parle fort et utilise des sous-titres dynamiques.")
        st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("Votre script apparaîtra ici une fois généré.")