import streamlit as st

st.set_page_config(
    page_title="NutriFit - Nutrição Alinhada ao Treino", layout="wide"
)

st.markdown(
    """
    <style>
    @import url('https://googleapis.com');
    
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #F8FAFC;
    }
    
    .main { background-color: #F8FAFC; }
    
    div[data-testid="stHeader"] { 
        background-color: #ffffff; 
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05), 0 2px 4px -1px rgba(0,0,0,0.03); 
    }
    
    h1, h2, h3, h4 { 
        color: #0F172A; 
        font-weight: 700;
    }
    
    .hero-box { 
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%); 
        padding: 45px; 
        border-radius: 16px; 
        color: white; 
        text-align: left; 
        margin-bottom: 35px;
        box-shadow: 0 10px 15px -3px rgba(59, 130, 246, 0.3);
    }
    
    .hero-box h2 { color: #ffffff; margin-bottom: 10px; }
    .hero-box p { color: #E2E8F0; font-size: 16px; }
    
    .card-box { 
        background-color: #ffffff; 
        padding: 25px; 
        border-radius: 16px; 
        border: 1px solid #E2E8F0; 
        min-height: 200px; 
        text-align: left; 
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05); 
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .card-box:hover {
        transform: translateY(-4px);
        box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1);
        border-color: #CBD5E1;
    }
    
    .card-box h3 { color: #1E3A8A; font-size: 20px; margin-bottom: 12px; }
    .card-box p { color: #475569; font-size: 14px; line-height: 1.6; }
    
    .plan-box { 
        background-color: #ffffff; 
        padding: 35px; 
        border-radius: 16px; 
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        margin-top: 20px; 
        margin-bottom: 20px; 
    }
    
    .login-container { 
        background-color: #ffffff; 
        padding: 40px; 
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05);
    }
    
    div[data-testid="stForm"] {
        border: none !important;
        padding: 0 !important;
        background-color: transparent !important;
        box-shadow: none !important;
    }
    
    div[data-testid="stColumn"] { display: flex; align-items: center; }
    .right-align { justify-content: flex-end; width: 100%; display: flex; gap: 12px; }
    .left-align { justify-content: flex-start; width: 100%; display: flex; }
    
    button[kind="primary"] { 
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%) !important; 
        color: white !important; 
        border: none !important; 
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 6px -1px rgba(220, 38, 38, 0.2) !important;
    }
    button[kind="primary"]:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 10px 15px -3px rgba(220, 38, 38, 0.4) !important;
    }
    
    button[kind="secondary"] {
        background-color: #ffffff !important;
        color: #475569 !important;
        border: 1px solid #D1D5DB !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
    }
    button[kind="secondary"]:hover {
        color: #1E3A8A !important;
        border-color: #3B82F6 !important;
        background-color: #F8FAFC !important;
        transform: translateY(-1px) !important;
    }
    </style>
""",
    unsafe_allow_html=True,
)

if "tela" not in st.session_state:
    st.session_state["tela"] = "home"
if "treino_gerado" not in st.session_state:
    st.session_state["treino_gerado"] = None
if "dieta_gerada" not in st.session_state:
    st.session_state["dieta_gerada"] = None

col_logo, col_vazio, col_login = st.columns(3)

with col_logo:
    st.markdown("<div class='left-align'>", unsafe_allow_html=True)
    if st.button("✨ NutriFit", key="brand_logo", type="secondary"):
        st.session_state["tela"] = "home"
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

with col_login:
    st.markdown("<div class='right-align'>", unsafe_allow_html=True)
    if st.session_state["tela"] != "home":
        if st.button("Voltar ao Início", key="btn_voltar", type="secondary"):
            st.session_state["tela"] = "home"
            st.rerun()
    if st.session_state["tela"] != "login":
        if st.button("Acessar Conta", key="btn_login", type="primary", use_container_width=True):
            st.session_state["tela"] = "login"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state["tela"] == "home":
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class='hero-box'>
            <h2>🏋️‍♂️ Seu Treino e sua Dieta em Perfeita Sintonia</h2>
            <p>Utilize nossa estrutura inteligente para organizar rotinas alimentares calculadas e cronogramas de exercícios otimizados para os seus objetivos físicos.</p>
        </div>
        """, 
        unsafe_allow_html=True
    )
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='card-box'><h3>🍎 Dieta Inteligente</h3><p>Calcule seus macronutrientes exatos em gramas e receba sugestões estruturadas de refeições baseadas no seu peso corporal.</p></div>", unsafe_allow_html=True)
        if st.button("Montar Dieta", key="home_btn_dieta", type="secondary", use_container_width=True):
            st.session_state["tela"] = "formulario_dieta"
            st.rerun()
    with col2:
        st.markdown("<div class='card-box'><h3>💪 Divisão de Treinos</h3><p>Monte uma planilha de exercícios focada em hipertrofia, definição ou ganho de condicionamento e resistência física geral.</p></div>", unsafe_allow_html=True)
        if st.button("Montar Treino", key="home_btn_treino", type="secondary", use_container_width=True):
            st.session_state["tela"] = "formulario_treino"
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)
    col_info1, col_info2, col_info3 = st.columns(3)
    with col_info1:
        st.markdown("<div class='card-box'><h3>📱 Por que usar este app?</h3><p>Centraliza sua rotina fitness calculando automaticamente o balanço perfeito entre o gasto calórico dos treinos e o consumo ideal de nutrientes.</p></div>", unsafe_allow_html=True)
    with col_info2:
        st.markdown("<div class='card-box'><h3>🥗 Importância da Dieta</h3><p>A alimentação é o combustível básico do corpo. Ela dita a regeneração muscular, fornece energia constante e controla a perda ou ganho de peso.</p></div>", unsafe_allow_html=True)
    with col_info3:
        st.markdown("<div class='card-box'><h3>⚡ Importância do Treino</h3><p>Os exercícios estimulam o ganho de massa magra, fortalecem o sistema cardiovascular e aceleram o metabolismo para queimar gordura com eficiência.</p></div>", unsafe_allow_html=True)

elif st.session_state["tela"] == "login":
    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.5, 1])

    with col2:
        st.markdown("<div class='login-container'>", unsafe_allow_html=True)
        st.markdown(
            "<h2 style='text-align: center; color: #1E3A8A; font-size: 28px; font-weight: 700; margin-bottom: 5px;'>👋 Bem-vindo</h2>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<p style='text-align: center; color: #64748B; font-size: 14px; margin-bottom: 30px;'>Conecte-se para acessar seu histórico de evolução</p>",
            unsafe_allow_html=True,
        )
        with st.form("login_form", clear_on_submit=True):
            email = st.text_input("Endereço de E-mail", placeholder="seuemail@exemplo.com")
            senha = st.text_input("Sua Senha Segura", type="password", placeholder="••••••••")
            st.markdown("<br>", unsafe_allow_html=True)
            enviar_login = st.form_submit_button("Entrar no Painel", use_container_width=True, type="primary")

            if enviar_login:
                if email and senha:
                    st.success(f"Login efetuado com sucesso! Bem-vindo, {email}.")
                    st.session_state["tela"] = "home"
                    st.rerun()
                else:
                    st.error("Por favor, preencha todos os campos obrigatórios.")
        st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state["tela"] == "formulario_dieta":
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='plan-box'>", unsafe_allow_html=True)
    st.markdown(
        "<h3 style='color: #1E3A8A; margin-bottom: 25px;'>📋 Dados para Cálculo da Dieta</h3>",
        unsafe_allow_html=True,
    )

    with st.form("dieta_form"):
        nome = st.text_input("Qual é o seu nome?")
        peso = st.number_input(
            "Qual é o seu peso em kg? (Ex: 75.5)",
            min_value=10.0,
            max_value=250.0,
            value=70.0,
            step=0.1,
        )
        objetivo = st.selectbox(
            "Qual é o seu objetivo principal?",
            ["Ganho de Massa Muscular (Hipertrofia)", "Emagrecimento / Definição", "Manutenção de Peso"],
        )
        foco_treino = st.selectbox(
            "Qual a intensidade do seu treino diário?",
            ["Leve (Caminhadas/Cardio leve)", "Moderado (Musculação 3-4x na semana)", "Intenso (Atleta/Treino pesado)"],
        )
        enviar_dieta = st.form_submit_button("Calcular Macronutrientes e Dieta", type="primary", use_container_width=True)

    if enviar_dieta:
        calorias_base = peso * 30
        
        if "Ganho" in objetivo:
            calorias_finais = calorias_base + 400
        g_proteina = peso * 2.2
        g_gordura = peso * 1.0
        g_carbo = (calorias_finais - ((g_proteina * 4) + (g_gordura * 9))) / 4

    elif "Emagrecimento" in objetivo:
        calorias_finais = calorias_base - 500
        g_proteina = peso * 2.4
        g_gordura = peso * 0.8
        g_carbo = (calorias_finais - ((g_proteina * 4) + (g_gordura * 9))) / 4

    else:
        calorias_finais = calorias_base
        g_proteina = peso * 2.0
        g_gordura = peso * 0.9
        g_carbo = (calorias_finais - ((g_proteina * 4) + (g_gordura * 9))) / 4

    st.session_state["dieta_gerada"] = {
        "nome": nome,
        "calorias": calorias_finais,
        "objetivo": objetivo,
        "prot": g_proteina,
        "carbo": g_carbo,
        "gord": g_gordura,
        "peso": peso
    }

    if st.session_state["dieta_gerada"] is not None:
        dados = st.session_state["dieta_gerada"]
        p = dados["peso"]
        st.markdown("---")
        st.success(f"### 🎉 Plano Estruturado com Sucesso para {dados['nome']}!")
        
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("🔥 Calorias Totais", f"{dados['calorias']:.0f} kcal")
        c2.metric("🍗 Proteínas", f"{dados['prot']:.0f}g")
        c3.metric("🍚 Carboidratos", f"{dados['carbo']:.0f}g")
        c4.metric("🥑 Gorduras", f"{dados['gord']:.0f}g")
        
        st.markdown("#### 🍳 Sugestão de Divisão Alimentar Diária com Gramaturas")
        
        if "Ganho" in dados["objetivo"]:
            v_ovos = p * 2.0
            v_aveia = p * 1.2
            v_banana = p * 1.5
            v_arroz = p * 2.5
            v_frango = p * 2.0
            v_feijao = p * 1.0
            v_pao = p * 1.5
            v_queijo = p * 0.5
            v_whey = p * 0.4
            v_batata = p * 2.5
            v_patinho = p * 2.0
            v_brocolis = p * 1.0
            st.info(f"Café da Manhã:\n- {v_ovos:.0f}g de Ovos Inteiros Mexidos\n- {v_aveia:.0f}g de Aveia em Flocos\n- {v_banana:.0f}g de Banana Prata\n\nAlmoço:\n- {v_arroz:.0f}g de Arroz Branco Cozido\n- {v_frango:.0f}g de Filé de Frango Grelhado\n- {v_feijao:.0f}g de Feijão Carioca Cozido\n\nCafé da Tarde / Pré-Treino:\n- {v_pao:.0f}g de Pão Integral\n- {v_queijo:.0f}g de Queijo Branco\n- {v_whey:.0f}g de Whey Protein\n\nJantar:\n- {v_batata:.0f}g de Batata Doce\n- {v_patinho:.0f}g de Patinho Moído\n- {v_brocolis:.0f}g de Brócolis no vapor")
            
        elif "Emagrecimento" in dados["objetivo"]:
            v_ovos = p * 1.5
            v_aveia = p * 0.7
            v_morango = p * 1.0
            v_arroz = p * 1.5
            v_frango = p * 2.2
            v_iogurte = p * 1.0
            v_whey = p * 0.4
            v_castanha = p * 0.15
            v_mandioca = p * 1.2
            v_peixe = p * 2.2
            v_legumes = p * 1.5
            st.info(f"Café da Manhã:\n- {v_ovos:.0f}g de Ovos Mexidos\n- {v_aveia:.0f}g de Aveia\n- {v_morango:.0f}g de Morangos\n\nAlmoço:\n- {v_arroz:.0f}g de Arroz Integral\n- {v_frango:.0f}g de Filé de Frango\n\nCafé da Tarde / Pré-Treino:\n- {v_iogurte:.0f}g de Iogurte Desnatado\n- {v_whey:.0f}g de Whey Protein\n- {v_castanha:.0f}g de Castanhas\n\nJantar:\n- {v_mandioca:.0f}g de Mandioca Cozida\n- {v_peixe:.0f}g de Filé de Peixe\n- {v_legumes:.0f}g de Mix de Legumes")
            
        else:
            v_ovos = p * 1.8
            v_aveia = p * 1.0
            v_mamao = p * 1.2
            v_arroz = p * 2.0
            v_frango = p * 2.0
            v_feijao = p * 1.0
            v_pao = p * 1.5
            v_recheio = p * 0.4
            v_batata = p * 2.0
            v_carne = p * 2.0
            v_vegetais = p * 1.2
            st.info(f"Café da Manhã:\n- {v_ovos:.0f}g de Ovos Mexidos\n- {v_aveia:.0f}g de Aveia\n- {v_mamao:.0f}g de Mamão\n\nAlmoço:\n- {v_arroz:.0f}g de Arroz\n- {v_frango:.0f}g de Filé de Frango\n- {v_feijao:.0f}g de Feijão\n\nCafé da Tarde / Pré-Treino:\n- {v_pao:.0f}g de Pão Integral\n- {v_recheio:.0f}g de Frango Desfiado\n\nJantar:\n- {v_batata:.0f}g de Batata Cozida\n- {v_carne:.0f}g de Carne Grelhada\n- {v_vegetais:.0f}g de Vegetais")
            
    st.markdown("", unsafe_allow_html=True)

elif st.session_state["tela"] == "formulario_treino":
    st.title("💪 Montagem de Treino")
    st.write("Formulário de treinos em desenvolvimento...")
