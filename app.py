import streamlit as st
import json
import os
import time

# Configuração da Interface
st.set_page_config(page_title="J.A.R.V.I.S. | PAY", layout="centered")

def jarvis_falar(texto):
    js = f"<script>var m=new SpeechSynthesisUtterance('{texto}');m.lang='pt-BR';window.speechSynthesis.speak(m);</script>"
    st.components.v1.html(js, height=0)

st.title("🛡️ PROTOCOLO DE PAGAMENTO")

# 1. ESCANEAR TELA
foto = st.camera_input("J.A.R.V.I.S. AGUARDANDO QR CODE")

if foto:
    # Simulando a leitura do valor do QR Code
    valor_detectado = 45.90 
    jarvis_falar(f"Senhor, identifiquei um pagamento de {valor_detectado} reais. Devo prosseguir?")
    st.warning(f"VALOR IDENTIFICADO: R$ {valor_detectado}")

    # 2. COMANDO DE VOZ (SIMULADO POR BOTÃO/TEXTO)
    if st.button("FALAR: 'PAGAR'"):
        jarvis_falar("Entendido. Acessando Mercado Pago e processando transação criptografada.")
        
        with st.status("PROCESSANDO PAGAMENTO...", expanded=True) as status:
            st.write("Conectando aos servidores Stark...")
            time.sleep(2)
            st.write("Autenticando via Mercado Pago...")
            time.sleep(2)
            status.update(label="PAGAMENTO CONCLUÍDO!", state="complete", expanded=False)

        # 3. ABRIR MERCADO PAGO
        st.success("PROTOCOLO FINALIZADO.")
        st.markdown(f'''
            <a href="mercadopago://payments/main" target="_self">
                <button style="width:100%; height:50px; background-color:#009EE3; color:white; border:none; border-radius:5px;">
                    CONFIRMAR NO APP MERCADO PAGO
                </button>
            </a>
            ''', unsafe_allow_html=True)

# Banco de Dados
if os.path.exists("missões.json"):
    with open("missões.json", 'r') as f:
        dados = json.load(f)
        st.sidebar.metric("BALANÇO", f"R$ {dados['total']}")