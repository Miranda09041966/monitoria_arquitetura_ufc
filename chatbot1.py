#título
#input campo de mensagem para usuário
#mostrar a mensagem que o usuário envio
#enviar a pergunta do usuário e enviar p/ uma AI responder
#exibir a resposta da AI
# Frameworks: streamlit, flask, djamgo, FastAPI
#streamlit --> frontend e backend 
# AI a ser usada ChapAI, OpenAI
import streamlit as st
# from openai import OpenAI
# #st.write("AnaClaraChatBot")
# # para visualizar necessário um prévia do site 
# # pedir do streamlit para visualizar no ar
# #usar o gemini que gratuito python -m pip install -U google-generativeai
# # usar o terminal python -m streamlit run chatbot1.py

import google.generativeai as genai

# 1. Cole sua chave do Gemini aqui
GOOGLE_API_KEY = st.secrets["minha_chave_google"]
genai.configure(api_key=GOOGLE_API_KEY)

# 2. Mudamos para o nome exato que apareceu na sua lista
#model = genai.GenerativeModel('models/gemini-2.0-flash')
#model = genai.GenerativeModel('gemini-1.5-flash')
model = genai.GenerativeModel('models/gemini-flash-latest')

import streamlit as st
import google.generativeai as genai
import base64 # Necessário para processar a imagem de fundo

# 1. CONFIGURAÇÃO DA PÁGINA (Sempre a primeira linha útil)
#st.set_page_config(page_title="Arquitetura UFC - Monitoria", page_icon="🏛️", layout="wide")
# 1. Configuração obrigatória
st.set_page_config(page_title="Arquitetura UFC", page_icon="🏛️")

# 2. Imagem de Fundo (Link Direto que você gerou)
url_direta = "https://i.ibb.co/Z6DySD1x/reitoria.jpg"

st.markdown(f"""
    <style>
    /* 1. Fundo com a Reitoria */
    .stApp {{
        background-image: url("https://i.ibb.co/Z6DySD1x/reitoria.jpg");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    /* 2. FORÇA A COR BRANCA EM TODOS OS NÍVEIS POSSÍVEIS */
    /* O uso de [data-testid="stHeader"] e .stMarkdown garante que o estilo não "fuja" */
    h1, h2, h3, .stMarkdown p, .stMarkdown span, [data-testid="stHeader"] {{
        color: white !important;
        text-shadow: 2px 2px 8px rgba(0,0,0,1) !important; /* Sombra forte para legibilidade */
        -webkit-text-fill-color: white !important; /* Comando extra para navegadores teimosos */
    }}

    /* 3. Mantém a transparência para não bloquear a fachada */
    [data-testid="stVerticalBlock"], .stColumn {{
        background-color: transparent !important;
    }}

    /* 4. Balões de chat brancos (para as respostas serem lidas em preto) */
    .stChatMessage {{
        background-color: rgba(255, 255, 255, 0.9) !important;
        border-radius: 10px !important;
    }}
    
    .stChatMessage p {{
        color: black !important;
        text-shadow: none !important;
        -webkit-text-fill-color: black !important;
    }}
    </style>
    """, unsafe_allow_html=True)

# 3. Título (Verifique se esta linha existe no seu código!)
st.title("🏛️ Monitoria de Arquitetura - UFC")
st.markdown("### Suporte acadêmico para Ana Clara")

# --- Lógica do Chatbot (Mantenha o seu código da IA aqui) ---
# Se o título ainda não aparecer, certifique-se de que st.title() 
# está logo abaixo do bloco st.markdown do CSS.

# 2. CONFIGURAÇÃO DA IA (Mantenha sua chave ...NooE aqui)
GOOGLE_API_KEY = st.secrets["minha_chave_google"]
genai.configure(api_key=GOOGLE_API_KEY)


# Instrução para agir como Professor de Arquitetura da UFC
instrucao = """
Você é um professor sênior de Arquitetura e Urbanismo da Universidade Federal do Ceará (UFC) com doutorado em Milão Itália. 
Suas respostas devem ser técnicas, elegantes e focadas em design, história da arquitetura e urbanismo.
"""

# Usando o modelo estável que funcionou
model = genai.GenerativeModel(
    model_name='models/gemini-flash-latest',
    system_instruction=instrucao
)

# 3. FUNÇÃO PARA COLOCAR IMAGEM DE FUNDO (Usando a imagem 6)
def add_bg_from_local(image_file):
    with open(image_file, "rb") as image_file:
        encoded_string = base64.b64encode(image_file.read())
    st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/png;base64,{encoded_string.decode()}");
        background-size: cover; /* Cobre toda a tela */
        background-position: center; /* Centraliza a imagem */
        background-repeat: no-repeat;
        background-attachment: fixed; /* Imagem fica parada ao rolar o chat */
    }}
    
    /* Adiciona um desfoque e escurece levemente o fundo para leitura */
    .stApp::before {{
        content: "";
        position: absolute;
        top: 0; left: 0; width: 100%; height: 100%;
        background-color: rgba(0, 0, 0, 0.2); /* Escurece 20% */
        backdrop-filter: blur(5px); /* Desfoque de 5px */
        z-index: -1;
    }}

    /* Estilo dos balões de chat para destacar no fundo */
    .stChatMessage {{
        background-color: rgba(255, 255, 255, 0.9) !important; /* Branco 90% transparente */
        border-radius: 15px !important;
        border: 1px solid #ddd !important;
        margin-bottom: 10px;
    }}
    
    /* Título em branco para contrastar */
    h1, h3, .stMarkdown p {{
        color: white !important;
    }}
    
    /* Input de texto */
    .stChatInputContainer {{
        background-color: white !important;
        border-radius: 10px;
    }}
    </style>
    """,
    unsafe_allow_html=True
    )

def add_bg_from_url():
    url_direta = "https://i.ibb.co/Z6DySD1x/reitoria.jpg"

    st.markdown(f"""
    <style>
    /* 1. Fixa a imagem no fundo de um jeito que ela não sobreponha nada */
    [data-testid="stAppViewContainer"] {{
        background-image: url("{url_direta}");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
    }}

    /* 2. Deixa a área onde o texto fica totalmente visível e com fundo claro */
    [data-testid="stVerticalBlock"] {{
        background-color: rgba(255, 255, 255, 0.85); /* Fundo branco para ler o texto */
        padding: 30px;
        border-radius: 15px;
    }}

    /* 3. Garante que o título e os textos fiquem pretos para contraste */
    h1, h2, h3, p, span {{
        color: #000000 !important;
    }}

    /* 4. Estilo dos balões de conversa */
    .stChatMessage {{
        background-color: #ffffff !important;
        border: 1px solid #ccc !important;
    }}
    </style>
    """, unsafe_allow_html=True)

add_bg_from_url()

# Inicializa o histórico
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

# Exibe as mensagens do histórico
for msg in st.session_state.mensagens:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Entrada do usuário
if prompt := st.chat_input("Como posso te ajudar hoje?"):
    # Mostra e guarda a mensagem do usuário
    st.session_state.mensagens.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Resposta da IA
    with st.chat_message("assistant"):
        try:
            # Envia a pergunta para o modelo 2.0-flash
            #response = model.generate_content(prompt)
            response = model.generate_content(f"Aja como um professor de Arquitetura e responda: {prompt}")
            st.markdown(response.text)
            
            # Guarda a resposta no histórico
            st.session_state.mensagens.append({"role": "assistant", "content": response.text})
            
        except Exception as e:
            st.error(f"Erro no Gemini: {e}")

