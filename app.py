import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="NutriFit - Nutrição Alinhada ao Treino",
    layout="wide"
)

st.markdown(
    """
    <style>
    @import url('https://googleapis.com');
    
    html, body, [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
        background-color: #F8FAFC;
    }
    .main {
        background-color: #F8FAFC;
        box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05), 0 2px 4px -1px rgba(0,0,0,0.03);
    }
    div[data-testid="stHeader"] {
        background-color: #ffffff;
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
    .hero-box h2 {
        color: #ffffff;
        margin-bottom: 10px;
    }
    .hero-box p {
        color: #ffffff;
        font-size: 16px;
    }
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
    .card-box h3 {
        color: #1E3A8A;
        font-size: 20px;
        margin-bottom: 12px;
    }
    .card-box p {
        color: #0F172A;
        font-size: 14px;
        line-height: 1.6;
    }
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
    button[data-testid="stBaseButton-primary"] {
        background: linear-gradient(135deg, #EF4444 0%, #DC2626 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-weight: 600 !important;
        transition: all 0.2s ease !important;
        box-shadow: 0 4px 6px -1px rgba(220, 38, 38, 0.2) !important;
    }
    button[data-testid="stBaseButton-primary"]:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 10px 15px -3px rgba(220, 38, 38, 0.4) !important;
    }
    button[data-testid="stBaseButton-secondary"] {
        background-color: #ffffff !important;
        color: #0F172A !important;
        border: 1px solid #D1D5DB !important;
        border-radius: 8px !important;
        padding: 10px 24px !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
    }
    button[data-testid="stBaseButton-secondary"]:hover {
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
    if st.button("✨ NutriFit", key="brand_logo", type="secondary"):
        st.session_state["tela"] = "home"
        st.rerun()

with col_login:
    sub_col1, sub_col2 = st.columns(2)
    
    if st.session_state["tela"] != "home":
        with sub_col1:
            if st.button("Voltar ao Início", key="btn_voltar", type="secondary", use_container_width=True):
                st.session_state["tela"] = "home"
                st.rerun()
                
    if st.session_state["tela"] != "login":
        with sub_col2:
            if st.button("Acessar Conta", key="btn_login", type="primary", use_container_width=True):
                st.session_state["tela"] = "login"
                st.rerun()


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
        st.markdown("<h2 style='text-align: center; color: #1E3A8A; font-size: 28px; font-weight: 700; margin-bottom: 25px;'>👋 Bem-vindo</h2>", unsafe_allow_html=True)
        
        with st.form("login_form", clear_on_submit=True):
            email = st.text_input("Endereço de E-mail")
            senha = st.text_input("Sua Senha Segura", type="password")
            st.markdown("<br>", unsafe_allow_html=True)
            enviar_login = st.form_submit_button("Entrar", type="primary", use_container_width=True)
            if enviar_login:
                st.success(f"Conectado com sucesso como: {email}")
        st.markdown("</div>", unsafe_allow_html=True)

elif st.session_state["tela"] == "formulario_dieta":
    st.markdown("<br>", unsafe_allow_html=True)
    col_input, col_result = st.columns([1, 1.8], gap="large")
    
    with col_input:
        st.markdown("<div class='plan-box' style='margin-top:0;'>", unsafe_allow_html=True)
        st.subheader("🍎 Configurar Perfil Nutricional")
        with st.form("dieta_form"):
            peso = st.number_input("Seu peso (kg)", min_value=30.0, max_value=200.0, value=70.0, step=0.1)
            objetivo = st.selectbox("Seu objetivo principal", ["Hipertrofia", "Definição", "Manutenção"])
            salvar = st.form_submit_button("Calcular Macronutrientes", type="primary", use_container_width=True)
            if salvar:
                st.session_state["dieta_gerada"] = {"peso": peso, "objetivo": objetivo}
        st.markdown("</div>", unsafe_allow_html=True)
        
    with col_result:
        if st.session_state.get("dieta_gerada") is not None:
            peso_user = st.session_state["dieta_gerada"]["peso"]
            obj_user = st.session_state["dieta_gerada"]["objetivo"]
            
            if obj_user == "Hipertrofia":
                prot, carb, gord, kcal = peso_user * 2.2, peso_user * 4.0, peso_user * 1.0, (peso_user * 35) + 400
            elif obj_user == "Definição":
                prot, carb, gord, kcal = peso_user * 2.4, peso_user * 2.0, peso_user * 0.8, (peso_user * 30) - 300
            else:
                prot, carb, gord, kcal = peso_user * 2.0, peso_user * 3.0, peso_user * 1.0, peso_user * 32

            st.subheader(f"📊 Meta Diária Calculada — {obj_user}")
            c1, c2, c3, c4 = st.columns(4)
            c1.metric("🔥 Calorias", f"{int(kcal)} kcal")
            c2.metric("🍗 Proteínas", f"{int(prot)}g")
            c3.metric("🍞 Carboidratos", f"{int(carb)}g")
            c4.metric("🥑 Gorduras", f"{int(gord)}g")

            st.markdown("<br>📋 <b>Estrutura de Refeições Sugerida</b>", unsafe_allow_html=True)
            df_refeicoes = pd.DataFrame({
                "Refeição": ["Café da Manhã", "Almoço", "Café da Tarde (Pré-Treino)", "Janta (Pós-Treino)"],
                "Sugestão de Alimentos": [
                    "Ovos mexidos, pão integral e mamão com aveia.",
                    "Arroz integral ou batata doce, filé de frango grelhado e salada verde.",
                    "Iogurte natural, banana picada, granola e whey protein.",
                    "Patinho moído ou peixe grelhado, purê de batata e legumes no vapor."
                ],
                "Proporção": ["20% dos macros", "35% dos macros", "15% dos macros", "30% dos macros"]
            })
            st.dataframe(df_refeicoes, use_container_width=True, hide_index=True)


            st.dataframe(df_refeicoes, use_container_width=True, hide_index=True)
        else:
            st.markdown("<b style='color: #0F172A;'>Preencha os dados ao lado e clique em 'Calcular Macronutrientes' para exibir seu plano profissional.</b>", unsafe_allow_html=True)

elif st.session_state["tela"] == "formulario_treino":
    st.markdown("<br>", unsafe_allow_html=True)
    col_input_t, col_result_t = st.columns([1, 1.8], gap="large")
    
    with col_input_t:
        st.markdown("<div class='plan-box' style='margin-top:0;'>", unsafe_allow_html=True)
        st.subheader("💪 Configurar Ficha de Treino")
        with st.form("treino_form"):
            frequencia = st.slider("Quantos dias por semana você pode treinar?", 1, 7, 4)
            foco = st.multiselect("Foco do treinamento", ["Membros Superiores", "Membros Inferiores", "Cardio", "Core"], default=["Membros Superiores", "Membros Inferiores"])
            salvar_t = st.form_submit_button("Estruturar Planilha", type="primary", use_container_width=True)
            
            if salvar_t:
                st.session_state["treino_gerado"] = {"frequencia": frequencia, "foco": foco}
        st.markdown("</div>", unsafe_allow_html=True)

    with col_result_t:
        if st.session_state["treino_gerado"] is not None:
            freq = st.session_state["treino_gerado"]["frequencia"]
            focos = st.session_state["treino_gerado"]["foco"]
            
            st.subheader(f"📅 Cronograma de Divisão — {freq} Dias por Semana")
            
            exercicios_base = {
                "Membros Superiores": [("Supino Reto", "4x 10", "Peito / Tríceps"), ("Puxada Alta", "4x 12", "Costas / Bíceps"), ("Desenvolvimento", "3x 10", "Ombros")],
                "Membros Inferiores": [("Agachamento Livre", "4x 8", "Quadríceps"), ("Stiff", "4x 10", "Posteriores"), ("Elevação Pélvica", "3x 12", "Glúteos")],
                "Cardio": [("Esteira HIIT", "20 min", "Cardiovascular"), ("Bike Estática", "30 min", "Resistência")],
                "Core": [("Prancha Ventral", "3x 45s", "Abdominais"), ("Abdominal Infra", "3x 15", "Lombar/Abdomen")]
            }
            
            lista_final_ex = []
            for f in focos:
                if f in exercicios_base:
                    for ex, series, group in exercicios_base[f]:
                        lista_final_ex.append({"Exercício": ex, "Séries x Repetições": series, "Foco Anatômico": group})
            
            if lista_final_ex:
                df_treino = pd.DataFrame(lista_final_ex)
                st.dataframe(df_treino, use_container_width=True, hide_index=True)
            else:
                st.warning("Selecione ao menos um grupamento foco no formulário lateral.")
                
            st.markdown("<br>💡 <b>Recomendações de Treinamento Profissional</b>", unsafe_allow_html=True)
            st.markdown("""
            * **Descanso**: Descanse entre 60 a 90 segundos entre as séries para recuperação do ATP muscular.
            * **Progressão de Carga**: Tente aumentar o peso ou o número de repetições gradativamente a cada semana.
            * **Execução**: Priorize a cadência controlada do movimento antes de aplicar cargas excessivas.
            """)
        else:
            st.markdown("<b style='color: #0F172A;'>Configure suas preferências e clique em 'Estruturar Planilha' para carregar a rotina completa.</b>", unsafe_allow_html=True)
