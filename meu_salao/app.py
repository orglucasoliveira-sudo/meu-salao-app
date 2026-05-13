import streamlit as st
import pandas as pd
import os
from datetime import datetime

# 1. Configuração Visual (Design Artístico)
st.set_page_config(page_title="Studio de Beleza", page_icon="💅")

# CSS para deixar com cara de App Moderno
st.markdown("""
    <style>
    .main { background-color: #FFF5F7; }
    .stButton>button { width: 100%; border-radius: 20px; background-color: #FF8FAB; color: white; border: none; }
    .stTextInput>div>div>input { border-radius: 15px; }
    h1 { color: #D63384; text-align: center; font-family: 'Playfair Display', serif; }
    </style>
    """, unsafe_allow_html=True)

# 2. Banco de Dados Simples (Arquivo CSV)
DB_FILE = "agendamentos.csv"
if not os.path.exists(DB_FILE):
    df = pd.DataFrame(columns=["Cliente", "Serviço", "Data", "Hora"])
    df.to_csv(DB_FILE, index=False)

# 3. Navegação (Menu tipo "Botoões")
st.title("🌸 Studio de Beleza")
menu = st.radio("Navegar para:", ["Início/Preços", "Agendar", "Área da Dona"], horizontal=True)

# --- TELA: INÍCIO E PREÇOS ---
if menu == "Início/Preços":
    st.image("https://images.unsplash.com/photo-1632345031435-8727f6897d53?q=80&w=400", caption="Seu momento de brilhar")
    st.subheader("✨ Tabela de Valores")
    col1, col2 = st.columns(2)
    with col1:
        st.write("💅 **Manicure:** R$ 35")
        st.write("👣 **Pedicure:** R$ 40")
    with col2:
        st.write("💖 **Combo:** R$ 70")
        st.write("🎨 **Arte/Desenho:** +R$ 10")

# --- TELA: AGENDAR ---
elif menu == "Agendar":
    st.subheader("📅 Reserve seu horário")
    with st.form("form_agendamento"):
        nome = st.text_input("Seu Nome Completo")
        servico = st.selectbox("O que vamos fazer?", ["Manicure", "Pedicure", "Combo", "Arte em Gel"])
        data = st.date_input("Escolha o dia")
        hora = st.selectbox("Escolha a hora", ["08:00", "09:00", "10:00", "14:00", "15:00", "16:00"])
        
        enviar = st.form_submit_button("Confirmar Agendamento")
        
        if enviar:
            if nome:
                novo_dado = pd.DataFrame([[nome, servico, str(data), hora]], columns=["Cliente", "Serviço", "Data", "Hora"])
                novo_dado.to_csv(DB_FILE, mode='a', header=False, index=False)
                st.success(f"Pronto, {nome}! Seu horário foi guardado com carinho.")
            else:
                st.error("Por favor, coloque seu nome.")

# --- TELA: ADMIN (DONA) ---
elif menu == "Área da Dona":
    senha = st.text_input("Senha de Acesso", type="password")
    if senha == "123": # Altere sua senha aqui
        st.subheader("📋 Sua Agenda")
        df_visu = pd.read_csv(DB_FILE)
        if not df_visu.empty:
            st.dataframe(df_visu)
            if st.button("Limpar Agenda"):
                os.remove(DB_FILE)
                st.rerun()
        else:
            st.info("Nenhum agendamento para hoje.")