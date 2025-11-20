import pandas as pd
import os
import time

# --- FUNÇÕES AUXILIARES (UX) ---

def limpar_tela():
    """Limpa o console para melhorar a visualização."""
    os.system('cls' if os.name == 'nt' else 'clear')

def aguardar(segundos):
    """Pausa a execução para simular processamento."""
    time.sleep(segundos)

# --- 1. FUNÇÕES DO PROJETO ---

def coletar_dados_usuario():
    """
    ESTRUTURA DE ENTRADA: Coleta informações iniciais e define quantas leituras serão feitas.
    """
    limpar_tela()
    print("..." * 10)
    print("📥 INICIALIZANDO SISTEMA WORKPLACE ANALYTICS...")
    print("..." * 10)
    aguardar(1.5)
    limpar_tela()

    print("\n--- 🏢 WorkPlace Analytics - Configuração ---")
    usuario = input("Digite o nome do responsável pelo ambiente: ")
    setor = input("Digite o setor (ex: Home Office, RH, TI): ")
    
    dados_brutos = []
    
    while True:
        try:
            n_leituras = int(input("Quantas leituras de sensores deseja registrar hoje? "))
            if n_leituras > 0:
                break
            print("Por favor, digite um número maior que 0.")
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")

    print("\n--- 📡 Iniciando Coleta de Dados ---")
    aguardar(1)
    
    # ESTRUTURA DE REPETIÇÃO
    for i in range(n_leituras):
        limpar_tela()
        print(f"--- Leitura {i+1}/{n_leituras} ---")
        print("Conectando aos sensores...")
        aguardar(1) 
        
        try:
            temp = float(input("🌡️  Temperatura atual (°C): "))
            umid = float(input("💧  Umidade atual (%): "))
            lux = float(input("💡  Luminosidade atual (%): "))
            
            print("\n✅ Dados capturados com sucesso!")
            aguardar(0.5)
            
            dados_brutos.append({
                "Responsavel": usuario,
                "Setor": setor,
                "Leitura_ID": i + 1,
                "Temperatura": temp,
                "Umidade": umid,
                "Luminosidade": lux
            })
        except ValueError:
            print("❌ Erro: Digite apenas números. Leitura ignorada.")
            aguardar(2)
            
    return dados_brutos

def processar_ambiente(dados):
    """
    Recebe a lista de dados brutos e aplica a lógica de negócios.
    """
    
    # FUNÇÃO DENTRO DE FUNÇÃO (Regra de Negócio Otimizada)
    def classificar_estado(temp, umid, lux):
        alertas = []

        # 1. Temperatura (🔴)
        if temp > 26:
            alertas.append("🔴 Alta")
        elif temp < 22:
            alertas.append("🔴 Baixa")

        # 2. Umidade (💧)
        if umid > 70:
            alertas.append("💧 Alta")
        elif umid < 40:
            alertas.append("💧 Baixa")
            
        # 3. Luminosidade (🔵)
        if lux > 70:
            alertas.append("🔵 Alta")
        elif lux < 30:
            alertas.append("🔵 Baixa")
            
        if not alertas:
            return "🟢 IDEAL"
        else:
            return " ".join(alertas) # Removemos o separador "|" para ficar mais limpo

    dados_processados = []
    
    for leitura in dados:
        status = classificar_estado(leitura["Temperatura"], leitura["Umidade"], leitura["Luminosidade"])
        
        leitura_completa = leitura.copy()
        leitura_completa["Status_Ambiente"] = status
        dados_processados.append(leitura_completa)

    # DATAFRAME
    df = pd.DataFrame(dados_processados)
    return df

def gerar_relatorio_final(df):
    """
    ESTRUTURA DE SAÍDA: Apresenta os resultados finais e metadados.
    """
    if df.empty:
        print("\nNenhum dado para gerar relatório.")
        return

    limpar_tela()
    print("🔄 Processando dados no servidor...")
    aguardar(1.5)
    print("📊 Calculando estatísticas de bem-estar...")
    aguardar(1.5)
    
    limpar_tela()
    print("="*60)
    print("📊 RELATÓRIO DE BEM-ESTAR E EFICIÊNCIA ENERGÉTICA")
    print("="*60)

    # Cabeçalho
    resp = df.iloc[0]["Responsavel"]
    st = df.iloc[0]["Setor"]
    
    print(f"👤 Responsável: {resp}")
    print(f"🏢 Setor: {st}")
    print("-" * 60)

    # --- LEGENDA (NOVO) ---
    print("\n📝 LEGENDA DE STATUS:")
    print("🔴 Temperatura  |  💧 Umidade  |  🔵 Luminosidade")
    print("🟢 IDEAL (Todos os parâmetros dentro da faixa aceitável)")
    print("-" * 60)
    
    print("\n--- Detalhamento das Leituras ---")
    colunas_visuais = ["Leitura_ID", "Temperatura", "Umidade", "Luminosidade", "Status_Ambiente"]
    
    # Ajuste de formatação para o DataFrame ficar alinhado
    print(df[colunas_visuais].to_string(index=False))
    
    print("\n" + "-"*60)
    
    # Estatísticas
    media_temp = df["Temperatura"].mean()
    media_umid = df["Umidade"].mean()
    media_lux = df["Luminosidade"].mean()
    
    total_leituras = len(df)
    leituras_ideais = df[df["Status_Ambiente"] == "🟢 IDEAL"].shape[0]
    porcentagem_ideal = (leituras_ideais / total_leituras) * 100
    
    print(f"🌡️  Temperatura Média: {media_temp:.1f}°C")
    print(f"💧  Umidade Média: {media_umid:.1f}%")
    print(f"💡  Luminosidade Média: {media_lux:.1f}%")
    print(f"✅  Índice de Conforto: {porcentagem_ideal:.1f}% do tempo")
    
    print("\n--- 📢 Conclusão ---")
    if porcentagem_ideal >= 80:
        print("Excelente! O ambiente promove saúde e eficiência.")
    elif porcentagem_ideal >= 50:
        print("Atenção: Oscilações podem afetar o foco e a saúde.")
    else:
        print("CRÍTICO: Ajustes necessários para evitar desconforto e fadiga.")
    print("="*60)

# --- BLOCO PRINCIPAL ---
if __name__ == "__main__":
    dados_input = coletar_dados_usuario()
    
    if dados_input:
        df_resultado = processar_ambiente(dados_input)
        gerar_relatorio_final(df_resultado)
    else:
        print("Programa encerrado.")