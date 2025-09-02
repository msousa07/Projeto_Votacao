import streamlit as st
import pandas as pd
import time
import random

# Configuração da página
st.set_page_config(
    page_title="Votação - Melhor GitHub da Turma",
    page_icon="⭐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Função para carregar/gerar dados dos alunos
def carregar_dados_alunos():
    try:
        # Tenta carregar de um arquivo CSV
        df = pd.read_csv('github_alunos.csv')
    except:
        # Dados de exemplo se o arquivo não existir
        dados_exemplo = {
            'Nome': ['Ana Silva', 'Carlos Santos', 'Maria Oliveira', 'João Pereira', 'Juliana Costa'],
            'GitHub': ['anadev', 'carloscodes', 'maria-tech', 'joaoprogrammer', 'julidev'],
            'GitHub_URL': [
                'https://github.com/anadev',
                'https://github.com/carloscodes', 
                'https://github.com/maria-tech',
                'https://github.com/joaoprogrammer',
                'https://github.com/julidev'
            ],
            'Votos': [0, 0, 0, 0, 0]
        }
        df = pd.DataFrame(dados_exemplo)
        # Salva o arquivo de exemplo
        df.to_csv('github_alunos.csv', index=False)
    
    return df

# Função para salvar votos
def salvar_voto(aluno_selecionado):
    df = carregar_dados_alunos()
    df.loc[df['Nome'] == aluno_selecionado, 'Votos'] += 1
    df.to_csv('github_alunos.csv', index=False)
    return df

# Função para verificar se usuário já votou
def verificar_voto():
    if 'ja_votou' not in st.session_state:
        st.session_state.ja_votou = False
    return st.session_state.ja_votou

# Carregar dados
df_alunos = carregar_dados_alunos()

# ------------------------------------------------- Sidebar
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/25/25231.png", width=100)
st.sidebar.title('⭐ Votação GitHub Stars')

# Verificar se já votou
ja_votou = verificar_voto()

if ja_votou:
    st.sidebar.success("✅ Você já votou!")
    st.sidebar.info("Obrigado por participar da votação!")
else:
    st.sidebar.info("💡 Escolha o melhor GitHub e clique em Votar!")

st.sidebar.markdown("---")
st.sidebar.subheader("Ranking Atual")
# Mostrar top 3
top_3 = df_alunos.nlargest(3, 'Votos')
for i, (_, row) in enumerate(top_3.iterrows()):
    emoji = ["🥇", "🥈", "🥉"][i]
    st.sidebar.markdown(f"{emoji} **{row['Nome']}**: {row['Votos']} votos")

# ----------------------------------------------- Principal 
st.title('⭐ Votação - Melhor GitHub da Turma')
st.markdown("### Descubra os melhores perfis GitHub dos seus colegas!")

# Abas para organização
tab1, tab2, tab3 = st.tabs(["🎯 Votação", "👥 Ver Todos os GitHub", "📊 Resultados"])

with tab1:
    if ja_votou:
        st.success("🎉 Obrigado por votar! Sua participação é muito importante!")
        st.balloons()
        
        # Mostrar quem recebeu o voto
        if 'ultimo_voto' in st.session_state:
            st.info(f"Você votou em: **{st.session_state.ultimo_voto}**")
        
        if st.button("🔄 Ver Resultados Atuais"):
            st.rerun()
    else:
        st.markdown("### ⏰ Tempo para votar!")
        
        # Contagem regressiva para criar expectativa
        countdown_placeholder = st.empty()
        with countdown_placeholder.container():
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.markdown("<h3 style='text-align: center; color: #4B9CD3;'>PREPAREM-SE PARA VOTAR!</h3>", 
                           unsafe_allow_html=True)
                
                countdown_text = st.empty()
                for i in range(3, 0, -1):
                    countdown_text.markdown(f"<h2 style='text-align: center; font-size: 60px;'>{i}</h2>", 
                                          unsafe_allow_html=True)
                    time.sleep(1)
                
                countdown_text.markdown(f"<h2 style='text-align: center; color: #4B9CD3; font-size: 60px;'>VOTE AGORA!</h2>", 
                                      unsafe_allow_html=True)
                time.sleep(1)
        
        countdown_placeholder.empty()
        
        # Formulário de votação
        st.markdown("### 🗳️ Escolha o melhor GitHub")
        
        # Selecionar aluno
        aluno_selecionado = st.selectbox(
            "Selecione o aluno com o melhor GitHub:",
            options=df_alunos['Nome'].tolist(),
            index=None,
            placeholder="Escolha um aluno..."
        )
        
        if aluno_selecionado:
            # Mostrar informações do GitHub selecionado
            aluno_info = df_alunos[df_alunos['Nome'] == aluno_selecionado].iloc[0]
            
            col1, col2 = st.columns([1, 2])
            with col1:
                st.markdown(f"**Nome:** {aluno_info['Nome']}")
                st.markdown(f"**GitHub:** [{aluno_info['GitHub']}]({aluno_info['GitHub_URL']})")
                st.markdown(f"**Votos atuais:** {aluno_info['Votos']}")
            
            with col2:
                st.markdown(f"🔗 [Acessar GitHub de {aluno_info['Nome']}]({aluno_info['GitHub_URL']})")
            
            # Botão para confirmar voto
            if st.button("✅ Confirmar Voto", type="primary"):
                df_alunos = salvar_voto(aluno_selecionado)
                st.session_state.ja_votou = True
                st.session_state.ultimo_voto = aluno_selecionado
                st.success(f"Voto confirmado para {aluno_selecionado}! ✅")
                st.balloons()
                time.sleep(2)
                st.rerun()

with tab2:
    st.markdown("### 👥 Todos os GitHub dos Alunos")
    
    # Mostrar todos os GitHub em cards
    cols = st.columns(3)
    for i, (_, row) in enumerate(df_alunos.iterrows()):
        with cols[i % 3]:
            st.markdown(f"""
            <div style='border: 2px solid #4B9CD3; border-radius: 10px; padding: 15px; margin: 10px 0;'>
                <h4>{row['Nome']}</h4>
                <p><strong>GitHub:</strong> {row['GitHub']}</p>
                <p><strong>Votos:</strong> {row['Votos']}</p>
                <a href='{row['GitHub_URL']}' target='_blank' style='color: white; background-color: #4B9CD3; padding: 8px 12px; border-radius: 5px; text-decoration: none;'>Visitar GitHub</a>
            </div>
            """, unsafe_allow_html=True)

with tab3:
    st.markdown("### 📊 Resultados Parciais")
    
    # Ordenar por votos
    df_ordenado = df_alunos.sort_values('Votos', ascending=False)
    
    # Mostrar ranking completo
    for i, (_, row) in enumerate(df_ordenado.iterrows()):
        emoji = "🥇" if i == 0 else "🥈" if i == 1 else "🥉" if i == 2 else "🔸"
        st.markdown(f"{emoji} **{row['Nome']}** - {row['Votos']} votos")
        
        # Barra de progresso visual
        max_votos = df_ordenado['Votos'].max() or 1
        progresso = row['Votos'] / max_votos
        st.progress(progresso)
    
    # Estatísticas
    total_votos = df_ordenado['Votos'].sum()
    st.markdown(f"**Total de votos:** {total_votos}")
    st.markdown(f"**Número de participantes:** {len(df_ordenado)}")

# Rodapé
st.markdown("---")
st.markdown("© 2025 Votação Melhor GitHub - Desenvolvido com Streamlit")

# Estilo CSS
st.markdown("""
<style>
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: #f0f2f6;
        border-radius: 4px 4px 0px 0px;
        gap: 1px;
        padding-top: 10px;
        padding-bottom: 10px;
    }
    .stTabs [aria-selected="true"] {
        background-color: #4B9CD3;
        color: white;
    }
    div[data-testid="stImage"] > img {
        border-radius: 10px;
        box-shadow: 0 4px 8px rgba(0,0,0,0.2);
    }
</style>
""", unsafe_allow_html=True)