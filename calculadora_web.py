import streamlit as st

# Configuração da página
st.set_page_config(
    page_title="Calculadora Moderna",
    page_icon="🧮",
    layout="centered"
)

# CSS customizado
st.markdown("""
<style>
.main {
    background-color: #0f172a;
}

.stApp {
    background: linear-gradient(to bottom right, #0f172a, #1e293b);
    color: white;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #38bdf8;
    margin-bottom: 10px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    margin-bottom: 30px;
}

.result-box {
    padding: 20px;
    border-radius: 15px;
    background-color: #1e293b;
    border: 1px solid #38bdf8;
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    color: #38bdf8;
    margin-top: 20px;
}
</style>
""", unsafe_allow_html=True)

# Título
st.markdown('<div class="title">🧮 Calculadora Moderna</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Feita com Python + Streamlit</div>', unsafe_allow_html=True)

# Inputs
num1 = st.number_input("Digite o primeiro número", value=0.0)
num2 = st.number_input("Digite o segundo número", value=0.0)

# Operações
operacao = st.selectbox(
    "Escolha a operação",
    [
        "Adição",
        "Subtração",
        "Multiplicação",
        "Divisão",
        "Exponenciação",
        "Módulo"
    ]
)

# Botão
if st.button("Calcular"):

    if operacao == "Adição":
        resultado = num1 + num2

    elif operacao == "Subtração":
        resultado = num1 - num2

    elif operacao == "Multiplicação":
        resultado = num1 * num2

    elif operacao == "Divisão":
        if num2 != 0:
            resultado = num1 / num2
        else:
            st.error("Erro: divisão por zero.")
            st.stop()

    elif operacao == "Exponenciação":
        resultado = num1 ** num2

    elif operacao == "Módulo":
        resultado = num1 % num2

    # Resultado
    st.markdown(
        f'<div class="result-box">Resultado: {resultado}</div>',
        unsafe_allow_html=True
    )

# Rodapé
st.markdown("---")
st.caption("Desenvolvido com Streamlit 🚀")