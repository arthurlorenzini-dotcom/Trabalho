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
    .card-box { background-color: white; padding: 20px; border-radius: 8px; border: 1px solid #e2e8f0; min-height: 180px; text-align: center; box-shadow: 0 4px 6px rgba(0,0,0,0.02); }
    .plan-box { background-color: #ffffff; padding: 25px; border-radius: 10px; border: 2px solid #1B4D3E; margin-top: 20px; }
    .macro-badge { display: inline-block; padding: 5px 12px; border-radius: 15px; font-weight: bold; color: white; margin-right: 5px; }
    div[data-testid="stColumn"] { display: flex; align-items: center; }
    .right-align { justify-content: flex-end; width: 100%; display: flex; }
    .left-align { justify-content: flex-start; width: 100%; display: flex; }
    </style>
""",
    unsafe_allow_html=True,
)

if "tela" not in st.session_state:
    st.session_state["tela"] = "home"

col_logo, col_vazio, col_login = st.columns([2, 8, 2])
with col_logo:
    if st.button("NutriFit", key="brand_logo", type="secondary"):
        st.session_state["tela"] = "home"
        st.rerun()
with col_login:
    st.markdown("<div class='right-align'>", unsafe_allow_html=True)
    if st.session_state["tela"] == "login":
        if st.button("Voltar ao Início", key="btn_voltar"):
            st.session_state["tela"] = "home"
            st.rerun()
    else:
        if st.button("Login", key="btn_login"):
            st.session_state["tela"] = "login"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state["tela"] == "login":
    st.markdown("<br><br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)

    with col2:
        st.markdown(
            "<h2 style='text-align: center; color: #1B4D3E;'>Acesse sua Conta</h2>",
            unsafe_allow_html=True,
        )
        with st.form("login_form", clear_on_submit=True):
            email = st.text_input("E-mail")
            senha = st.text_input("Senha", type="password")
            enviar_login = st.form_submit_button("Entrar")

            if enviar_login:
                if email and senha:
                    st.success(f"Login efetuado com sucesso! Bem-vindo, {email}.")
                    st.session_state["tela"] = "home"
                else:
                    st.error("Por favor, preencha todos os campos.")

else:
    st.markdown(
        """
        <div class='hero-box'>
            <h1 style='color: white; font-size: 36px; margin-bottom: 15px;'>Alinhe sua alimentação ao seu treino</h1>
            <p style='color: #e2e8f0; font-size: 16px; margin-bottom: 25px;'>Planos alimentares baseados em Inteligência Artificial para jovens, atletas iniciantes e você que busca mais qualidade de vida sem gastar muito.</p>
        </div>
    """,
        unsafe_allow_html=True,
    )

    col_btn_left, col_btn_rest = st.columns([3, 9])
    with col_btn_left:
        st.markdown("<div class='left-align'>", unsafe_allow_html=True)
        if st.button("Criar Minha Dieta", key="action_cta", type="primary"):
            st.session_state["tela"] = "formulario_dieta"
            st.rerun()
        st.markdown("</div>", unsafe_allow_html=True)

    if st.session_state["tela"] == "formulario_dieta":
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

            enviar_dados = st.form_submit_button("Gerar Meu Plano Inteligente")

            if enviar_dados and nome:
                if "Massa" in objetivo:
                    calorias = int(peso * 35)
                    proteinas = int(peso * 2.2)
                    gorduras = int(peso * 1.0)
                    carboidratos = int((calorias - (proteinas * 4) - (gorduras * 9)) / 4)
                    cafe = "Aveia, banana, leite desnatado e 30g de Whey Protein."
                    almoco = "Arroz integral, feijão, 150g de peito de frango grelhado e salada verde."
                    jantar = "Purê de batata doce, 150g de patinho moído e legumes cozidos."
                elif "Emagrecimento" in objetivo:
                    calorias = int(peso * 24)
                    proteinas = int(peso * 2.4)
                    gorduras = int(peso * 0.8)
                    carboidratos = int((calorias - (proteinas * 4) - (gorduras * 9)) / 4)
                    cafe = "Omelete de 3 ovos (1 gema), 1 fatia de pão integral e mamão."
                    almoco = "120g de filé de tilápia, bastante brócolis, repolho e 80g de arroz integral."
                    jantar = "Salada de folhas completas, 130g de peito de frango desfiado e azeite de oliva."
                else:
                    calorias = int(peso * 30)
                    proteinas = int(peso * 2.0)
                    gorduras = int(peso * 0.9)
                    carboidratos = int((calorias - (proteinas * 4) - (gorduras * 9)) / 4)
                    cafe = "Iogurte natural integral, granola sem açúcar e morangos."
                    almoco = "Arroz branco, feijão, 130g de carne bovina magra e salada variada."
                    jantar = "Macarrão integral com molho de tomate caseiro e 140g de peito de frango."

                st.markdown("---")
                st.balloons()
                st.markdown(
                    f"### 🎉 Plano Gerado com Sucesso para {nome}!"
                )
                st.markdown(
                    f"**Meta Calórica Diária Estimada:** {calorias} kcal"
                )

                c_macro1, c_macro2, c_macro3 = st.columns(3)
                with c_macro1:
                    st.info(f"🍗 **Proteínas:** {proteinas}g")
                with c_macro2:
                    st.success(f"🍞 **Carboidratos:** {carboidratos}g")
                with c_macro3:
                    st.warning(f"🥑 **Gorduras:** {gorduras}g")

                st.markdown("#### 🍽️ Sugestão de Cardápio Base:")
                st.write(f"🌅 **Café da Manhã:** {cafe}")
                st.write(f"☀️ **Almoço:** {almoco}")
                st.write(f"🌙 **Jantar:** {jantar}")
        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(
        "<br><h3 style='text-align: center; color: #1B4D3E;'>Por Que Escolher o NutriFit?</h3>",
        unsafe_allow_html=True,
    )
    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(
            "<div class='card-box'><h4>📈 Eficiência</h4><p style='font-size:13px; color:#4A5568;'>Dietas eficientes feitas para potencializar e mostrar resultados em seu treino.</p></div>",
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            "<div class='card-box'><h4>🗣️ Acessibilidade</h4><p style='font-size:13px; color:#4A5568;'>Preparado para ferramentas de voz focadas em acessibilidade para deficientes visuais.</p></div>",
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            "<div class='card-box'><h4>💰 Baixo Custo</h4><p style='font-size:13px; color:#4A5568;'>Nutrição inteligente acessível diretamente no seu app, sem pesar no seu bolso.</p></div>",
            unsafe_allow_html=True,
        )

    st.markdown(
        "<br><hr><p style='text-align: center; font-size: 12px; color: #718096;'>Projeto Desenvolvido por: Arthur F. e Jean G.</p>",
        unsafe_allow_html=True,
    )
