import streamlit as st

st.set_page_config(
    page_title="NutriFit - Nutrição Alinhada ao Treino", layout="wide"
)

st.markdown(
    """
    <style>
    .main { background-color: #F4F9F4; }
    div[data-testid="stHeader"] { background-color: white; box-shadow: 0 2px 10px rgba(0,0,0,0.05); }
    h1 { color: #1B4D3E; font-family: 'Segoe UI', sans-serif; text-align: left; }
    p { text-align: left; }
    .hero-box { background: linear-gradient(135deg, #1b4d3e 0%, #2c7a5f 100%); padding: 40px; border-radius: 10px; color: white; text-align: left; margin-bottom: 30px; }
    
    .card-box { 
        background-color: white; 
        padding: 20px; 
        border-radius: 8px; 
        border: 1px solid #e2e8f0; 
        min-height: 180px; 
        text-align: center; 
        box-shadow: 0 4px 6px rgba(0,0,0,0.02); 
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .card-box:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 20px rgba(0,0,0,0.08);
    }
    
    .plan-box { background-color: #ffffff; padding: 25px; border-radius: 10px; border: 2px solid #1B4D3E; margin-top: 20px; margin-bottom: 20px; }
    
    .login-container { 
        background-color: transparent; 
        padding: 40px; 
    }
    
    div[data-testid="stForm"] {
        border: none !important;
        padding: 0 !important;
        background-color: transparent !important;
        box-shadow: none !important;
    }
    
    div[data-testid="stColumn"] { display: flex; align-items: center; }
    .right-align { justify-content: flex-end; width: 100%; display: flex; gap: 10px; }
    .left-align { justify-content: flex-start; width: 100%; display: flex; }
    
    button[kind="primary"] { 
        background-color: #ff4b4b !important; 
        color: white !important; 
        border: none !important; 
        transition: transform 0.2s ease, background-color 0.2s ease, box-shadow 0.2s ease !important;
    }
    button[kind="primary"]:hover {
        background-color: #e03e3e !important;
        transform: translateY(-2px) !important;
        box-shadow: 0 5px 15px rgba(255, 75, 75, 0.3) !important;
    }
    
    button[kind="secondary"] {
        transition: transform 0.2s ease, background-color 0.2s ease, box-shadow 0.2s ease !important;
    }
    button[kind="secondary"]:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 5px 12px rgba(0,0,0,0.05) !important;
    }
    </style>
""",
    unsafe_allow_html=True,
)

if "tela" not in st.session_state:
    st.session_state["tela"] = "home"

col_logo, col_vazio, col_login = st.columns([2, 8, 2])

with col_logo:
    st.markdown("<div class='left-align'>", unsafe_allow_html=True)
    if st.button("NutriFit", key="brand_logo", type="secondary"):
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
        if st.button("Entrar", key="btn_login", type="primary", use_container_width=True):
            st.session_state["tela"] = "login"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state["tela"] == "home":
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class='hero-box'>
            <h2>🏋️‍♂️ Seu Treino e sua Dieta em Perfeita Sintonia</h2>
            <p>Utilize nossa Inteligência Artificial para estruturar rotinas alimentares e cronogramas de exercícios otimizados para os seus objetivos físicos.</p>
        </div>
        """, 
        unsafe_allow_html=True
    )
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='card-box'><h3>🍎 Dieta Inteligente</h3><p>Calcule seus macronutrientes e receba sugestões de refeições com base nos seus treinos.</p></div>", unsafe_allow_html=True)
        if st.button("Faça agora", key="home_btn_dieta", type="secondary", use_container_width=True):
            st.session_state["tela"] = "formulario_dieta"
            st.rerun()
    with col2:
        st.markdown("<div class='card-box'><h3>💪 Divisão de Treinos</h3><p>Monte uma planilha de exercícios focada em hipertrofia, definição ou resistência.</p></div>", unsafe_allow_html=True)
        if st.button("Faça agora", key="home_btn_treino", type="secondary", use_container_width=True):
            st.session_state["tela"] = "formulario_treino"
            st.rerun()

    st.markdown("<br><br>", unsafe_allow_html=True)
    col_info1, col_info2, col_info3 = st.columns(3)
    with col_info1:
        st.markdown("<div class='card-box'><h3>📱 Por que usar este app?</h3><p>Centraliza sua rotina fitness calculando automaticamente o balanço perfeito entre o gasto calórico dos treinos e o consumo ideal de nutrientes.</p></div>", unsafe_allow_html=True)
    with col_info2:
        st.markdown("<div class='card-box'><h3>🥗 Importância da Dieta</h3><p>A alimentação é o combustível básico do corpo. Ela dita a regeneração muscular, fornece energia constante e controla a perda ou ganho de peso.</p></div>", unsafe_allow_html=True)
    with col_info3:
        st.markdown("<div class='card-box'><h3>⚡ Importância do Treino</h3><p>Os exercícios estimulam o ganho de massa magra, fortalecem o sistema cardiovascular e aceleram o metabolismo para queimar gordura com eficiência.</p></div>", unsafe_allow_html=True)

elif st.session_state["tela"] == "login":
    st.markdown("<br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns([1, 1.2, 1])

    with col2:
        st.markdown("<div class='login-container'>", unsafe_allow_html=True)
        st.markdown(
            "<h2 style='text-align: center; color: #1B4D3E; font-size: 28px; font-weight: 700; margin-bottom: 5px;'>👋 Bem-vindo</h2>",
            unsafe_allow_html=True,
        )
        st.markdown(
            "<p style='text-align: center; color: #718096; font-size: 14px; margin-bottom: 30px;'>Conecte-se para acessar seu histórico de evolução</p>",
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
        "<h3 style='color: #1B4D3E;'>📋 Dados para Montagem da Dieta</h3>",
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
            ["Leve (Caminhadas/Cardio leve)", "Moderado (Musculação 3-4x na semana)", "Intenso (Atleta/Treino pesado diário)"],
        )
        horario_treino = st.selectbox(
            "Em qual período você costuma treinar?",
            ["Manhã (6h às 12h)", "Tarde (12h às 18h)", "Noite (18h às 22h)"]
        )

        enviar_dados = st.form_submit_button("Gerar Meu Plano Inteligente", type="secondary")

        if enviar_dados:
            if nome:
                if "Massa" in objetivo:
                    calorias = int(peso * 35)
                    proteinas = int(peso * 2.2)
                    gorduras = int(peso * 1.0)
                    carboidratos = int((calorias - (proteinas * 4) - (gorduras * 9)) / 4)
                    
                    cafe = "Aveia, banana, leite desnatado e 30g de Whey Protein."
                    almoco = "Arroz integral, feijão, 150g de peito de frango grelhado e salada verde."
                    tarde = "Iogurte natural com 15g de castanhas e uma maçã."
                    pre_treino = "2 fatias de pão de forma com geleia de frutas e 1 xícara de café preto."
                    jantar = "Purê de batata doce, 150g de patinho moído e legumes cozidos."
                    ceia = "Abacate amassado com gotas de limão e 4 ovos cozidos (apenas as claras)."
                    
                elif "Emagrecimento" in objetivo:
                    calorias = int(peso * 24)
                    proteinas = int(peso * 2.4)
                    gorduras = int(peso * 0.8)
                    carboidratos = int((calorias - (proteinas * 4) - (gorduras * 9)) / 4)
                    
                    cafe = "Omelete de 3 ovos (1 gema), 1 fatia de pão integral e mamão."
                    almoco = "120g de filé de tilápia, bastante brócolis, repolho e 80g de arroz integral."
                    tarde = "Mix de oleaginosas (15g de castanhas) e chá verde."
                    pre_treino = "1 banana picada com 1 colher de sopa de farelo de aveia."
                    jantar = "Salada de folhas completas, 130g de peito de frango desfiado e azeite de oliva."
                    ceia = "Chá de camomila e 30g de chocolate 85% cacau."
                    
                else:
                    calorias = int(peso * 30)
                    proteinas = int(peso * 2.0)
                    gorduras = int(peso * 0.9)
                    carboidratos = int((calorias - (proteinas * 4) - (gorduras * 9)) / 4)
                    
                    cafe = "Iogurte natural integral, granola sem açúcar e morangos."
                    almoco = "Arroz branco, feijão, 130g de carne bovina magra e salada variada."
                    tarde = "1 fatia de bolo integral caseiro e uma xícara de café com leite desnatado."
                    pre_treino = "Tapioca recheada com 2 ovos mexidos."
                    jantar = "Macarrão integral com molho de tomate caseiro e 140g de peito de frango."
                    ceia = "1 taça de gelatina zero açúcar."

                st.markdown("---")
                st.balloons()
                st.markdown(f"### 🎉 Plano Gerado com Sucesso para {nome}!")
                st.markdown(f"⏱️ **Horário de treino informado:** {horario_treino}")
                st.markdown(f"**Meta Calórica Diária Estimada:** {calorias} kcal")

                c_macro1, c_macro2, c_macro3 = st.columns(3)
                with c_macro1:
                    st.metric(label="Proteínas", value=f"{proteinas}g")
                with c_macro2:
                    st.metric(label="Carboidratos", value=f"{carboidratos}g")
                with c_macro3:
                    st.metric(label="Gorduras", value=f"{gorduras}g")

                st.markdown("#### 🍽️ Sugestão de Cardápio:")
                st.write(f"**Café da Manhã:** {cafe}")
                st.write(f"**Almoço:** {almoco}")
                st.write(f"**Café da Tarde:** {tarde}")
                st.write(f"**Pré-Treino:** {pre_treino}")
                st.write(f"**Jantar:** {jantar}")
                st.write(f"**Ceia:** {ceia}")
            else:
                st.error("Por favor, preencha o seu nome para gerar o plano.")
    st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state["tela"] == "formulario_treino":
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='plan-box'>", unsafe_allow_html=True)
    st.markdown("<h3 style='color: #1B4D3E;'>📋 Dados para Montagem do Treino</h3>", unsafe_allow_html=True)
    
    with st.form("treino_form"):
        nome_treino = st.text_input("Qual é o seu nome?")
        experiencia = st.radio("Qual seu nível de experiência na musculação?", ["Iniciante", "Intermediário", "Avançado"])
        dias_disponiveis = st.slider("Quantos dias por semana você pode treinar?", 1, 7, 4)
        
        enviar_treino = st.form_submit_button("Gerar Minha Planilha de Treino", type="secondary")
        
        if enviar_treino:
            if nome_treino:
                st.markdown("---")
                st.balloons()
                st.markdown(f"### 🏋️‍♂️ Cronograma de Exercícios de {nome_treino} ({experiencia})")
                st.info(f"Treino estruturado para uma frequência de {dias_disponiveis} dias na semana.")
                st.write("• **Treino Principal:** Foco em exercícios multiarticulares (Agachamento, Supino e Levantamento Terra).")
                st.write("• **Volume de Séries:** 3 a 4 séries de 8 a 12 repetições por exercício, buscando a falha concêntrica.")
            else:
                st.error("Por favor, preencha o seu nome para gerar o cronograma.")
    st.markdown("</div>", unsafe_allow_html=True)
