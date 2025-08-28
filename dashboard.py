import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from scipy import stats
from statsmodels.stats.weightstats import ztest
import io

# Configuração da página
st.set_page_config(
    page_title="CP1 | Guilherme Cezarino Simoes ",
    page_icon="📊",
    layout="wide"
)

# --- FUNÇÃO PARA CARREGAR OS DADOS (COM CACHE) ---
@st.cache_data
def load_data():
    try:
        # Tenta carregar o novo arquivo CSV
        df = pd.read_csv('BMW sales data (2010-2024).csv')
        return df
    except FileNotFoundError:
        st.error("Erro: O arquivo 'BMW sales data (2010-2024).csv' não foi encontrado. Certifique-se de que ele está na mesma pasta que o seu script.")
        return pd.DataFrame() # Retorna um DataFrame vazio em caso de erro

# Carregar os dados
df_original = load_data()

# --- BARRA LATERAL (NAVEGAÇÃO) ---
with st.sidebar:
    st.image("image.png", width=150)
    st.title("Guilherme Cezarino Simoes")
    st.write("Estudante de Engenharia de Software")

    pagina_selecionada = st.radio(
        "Navegue pelas seções:",
        ("Home", "Formação e Experiência", "Skills", "Análise de Dados"),
        key="navigation"
    )

    st.write("---")
    st.write("Projeto de CP1 - FIAP")
    st.write("© 2023 Guilherme Cezarino Simoes")

# --- PÁGINAS DO PORTFÓLIO ---

def pagina_home():
    st.title("Guilherme Cezarino Simoes")
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Informações de Contato")
        st.write("📍 São Paulo, Penha")
        st.write("📧 guilhermecezarino05@gmail.com")
        st.write("📞 +55 (11) 98365-2998")
    with col2:
        st.subheader("Presença Online")
        st.markdown("🔗 [LinkedIn](https://github.com/GuilhermeCezarinoSimoes)")
        st.markdown("🔗 [GitHub](https://github.com/GuilhermeCezarinoSimoes)")
    st.markdown("---")
    st.subheader("🎯 Objetivo Profissional")
    st.info("Busco ativamente por uma oportunidade de Jovem Aprendiz, Estágio, Trainee ou Junior na área de Tecnologia da Informação (TI). Meu objetivo é aplicar e aprofundar meus conhecimentos em programação e engenharia de software, contribuindo de forma prática para projetos e desafios do mercado.")

def pagina_formacao_experiencia():
    st.title("📚 Formação Acadêmica e Cursos")
    st.markdown("---")
    st.subheader("🎓 Formação Acadêmica")
    st.markdown("- **Engenharia de Software** - FIAP (Cursando)")
    st.markdown("- **Ensino Médio** (Concluído em Dez/2023)")
    st.markdown("---")
    st.subheader("📜 Cursos de Aprimoramento")
    st.markdown("- **Algoritmos: Aprenda a programar** - FIAP (2024)\n- **Formação Linguagem C** - ALURA (2024)\n- **Formação Full stack JavaScript** - ALURA (2024)\n- **Power BI Desktop** - ALURA (2024)\n- **Formação Python com Orientação a Objetos** - ALURA (2024)\n- **Formação Conhecendo SQL** - ALURA (2024)\n- **Introdução a Game Design** - Colégio Internacional Radial (2023)")

def pagina_skills():
    st.title("💡 Habilidades e Competências")
    st.markdown("---")
    st.subheader("🛠️ Tech Skills")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.success("**Linguagens de Programação**")
        st.markdown("- Python\n- Java\n- JavaScript\n- C\n- HTML & CSS")
    with col2:
        st.success("**Frameworks, BDs e Ferramentas**")
        st.markdown("- React.js, Node.js\n- SQL (Oracle, SQLite)\n- Git & GitHub\n- VSCode, IntelliJ\n- Figma")
    with col3:
        st.success("**Conceitos e Outros**")
        st.markdown("- Programação Orientada a Objetos\n- Design Thinking\n- Pacote Office\n- Power BI & Power Query")
    st.markdown("---")
    st.subheader("🌐 Línguas")
    st.markdown("- **Português**: Nativo\n- **Inglês**: Avançado/C1\n- **Espanhol**: Básico")
    st.markdown("---")
    st.subheader("🤝 Soft Skills")
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("✓ Responsabilidade\n✓ Inteligência\n✓ Proatividade\n✓ Disciplina")
    with c2:
        st.markdown("✓ Empenho\n✓ Respeito\n✓ Criatividade")

def pagina_analise_dados():
    st.title("📊 Análise de Dados: Vendas da BMW (2010-2024)")
    st.markdown("---")
    
    # Validação do DataFrame
    if df_original.empty:
        return

    # 1. Apresentação dos dados e variáveis
    st.subheader("1. Apresentação e Tipos de Variáveis")
    st.write("Este conjunto de dados contém informações históricas sobre as vendas de veículos da BMW de 2010 a 2024. O objetivo é analisar o desempenho de vendas, os modelos mais populares e as tendências de mercado por região.")
    st.write("---")
    st.markdown("**Tipos de Variáveis**")
    st.dataframe(df_original.head())
    
    # Use io.StringIO para capturar a saída de df.info()
    buffer = io.StringIO()
    df_original.info(buf=buffer)
    s = buffer.getvalue()
    st.text(s)
    
    st.write("---")
    st.markdown("**Principais Perguntas de Análise:**")
    st.markdown("- Qual modelo da BMW foi o mais vendido no período?")
    st.markdown("- Qual foi a evolução das vendas totais ao longo dos anos?")
    st.markdown("- Existe uma diferença significativa na média de vendas entre as regiões?")
    st.write("---")

    # 2. Análise descritiva
    st.subheader("2. Análise Descritiva dos Dados")
    st.markdown("**Medidas Centrais de Vendas**")
    # LINHA CORRIGIDA
    st.write(f"**Média Anual de Vendas:** {df_original['Sales_Volume'].mean():.2f}")
    st.write(f"**Mediana Anual de Vendas:** {df_original['Sales_Volume'].median():.2f}")
    st.write(f"**Desvio Padrão Anual de Vendas:** {df_original['Sales_Volume'].std():.2f}")
    st.write("---")
    
    st.markdown("**Modelos Mais Populares**")
    vendas_por_modelo = df_original.groupby('Model')['Sales_Volume'].sum().sort_values(ascending=False).head(5)
    st.bar_chart(vendas_por_modelo)
    
    st.markdown("**Evolução das Vendas ao Longo dos Anos**")
    vendas_por_ano = df_original.groupby('Year')['Sales_Volume'].sum().reset_index()
    fig_line = px.line(vendas_por_ano, x='Year', y='Sales_Volume', title='Vendas Totais da BMW (2010-2024)', markers=True)
    st.plotly_chart(fig_line)
    st.write("---")
    
    st.markdown("**Correlação entre Preço e Vendas**")
    correlation = df_original['Sales_Volume'].corr(df_original['Price_USD'])
    st.write(f"A correlação entre Vendas e Preço é de: {correlation:.2f}")
    fig_scatter = px.scatter(df_original, x="Price_USD", y="Sales_Volume", title="Correlação entre Preço e Vendas")
    st.plotly_chart(fig_scatter)
    st.write("Uma correlação próxima de 0, como neste caso, sugere que não há uma relação linear forte entre o preço do carro e a quantidade de unidades vendidas.")
    st.write("---")

    # 3. Intervalos de Confiança e Testes de Hipótese
    st.subheader("3. Intervalos de Confiança e Testes de Hipótese")
    
    # Exemplo 1: Teste t para comparar médias de vendas entre regiões
    st.markdown("**Teste de Hipótese: Há diferença nas vendas médias entre duas regiões?**")
    # LINHA CORRIGIDA
    st.write("Vamos usar um **Teste t** para verificar se a média de vendas da região 'North America' é significativamente diferente da média da 'South America'.")
    
    vendas_norte = df_original[df_original['Region'] == 'North America']['Sales_Volume']
    vendas_sul = df_original[df_original['Region'] == 'South America']['Sales_Volume']
    
    if not vendas_norte.empty and not vendas_sul.empty:
        t_statistic, p_value = stats.ttest_ind(vendas_norte, vendas_sul)
        st.write(f"Estatística t: {t_statistic:.2f}")
        st.write(f"Valor-p: {p_value:.3f}")
        
        if p_value < 0.05:
            st.success("Com um valor-p de {:.3f}, rejeitamos a hipótese nula. Há uma diferença estatisticamente significativa na média de vendas entre as regiões North America e South America.".format(p_value))
        else:
            st.warning("Com um valor-p de {:.3f}, não rejeitamos a hipótese nula. Não há evidências de uma diferença estatisticamente significativa nas vendas médias entre as regiões.".format(p_value))
    else:
        st.warning("Dados insuficientes para realizar o teste de hipótese. Verifique se as regiões 'North America' e 'South America' estão no seu dataset.")
    st.write("---")

    # Exemplo 2: Intervalo de Confiança para a média de vendas
    st.markdown("**Intervalo de Confiança para a Média de Vendas Anuais**")
    st.write("Vamos calcular um **Intervalo de Confiança de 95%** para a média de vendas anuais de toda a série de dados, o que nos dá uma faixa de valores para a verdadeira média da população de vendas.")
    
    # Cálculo do IC
    media_vendas = df_original['Sales_Volume'].mean()
    std_vendas = df_original['Sales_Volume'].std()
    n = len(df_original)
    
    # Usando a distribuição t, já que a amostra é relativamente pequena para dados de 15 anos
    graus_liberdade = n - 1
    t_critical = stats.t.ppf(0.975, graus_liberdade)
    erro_padrao = std_vendas / np.sqrt(n)
    
    intervalo_confianca = (
        media_vendas - t_critical * erro_padrao,
        media_vendas + t_critical * erro_padrao
    )
    
    st.info(f"O intervalo de confiança de 95% para a média de vendas anuais é: [{intervalo_confianca[0]:,.0f}, {intervalo_confianca[1]:,.0f}]")
    st.write("Isso significa que temos 95% de confiança de que a verdadeira média de vendas da população está dentro deste intervalo.")
    st.write("---")


# --- LÓGICA DE EXIBIÇÃO DE PÁGINAS ---
if pagina_selecionada == "Home":
    pagina_home()
elif pagina_selecionada == "Formação e Experiência":
    pagina_formacao_experiencia()
elif pagina_selecionada == "Skills":
    pagina_skills()
elif pagina_selecionada == "Análise de Dados":
    pagina_analise_dados()