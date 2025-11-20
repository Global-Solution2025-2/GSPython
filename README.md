# 🏢 WorkPlace Analytics - Gestão de Ambientes Híbridos

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas)
![Global Solution](https://img.shields.io/badge/FIAP-Global_Solution_2025-ed145b?style=for-the-badge)

## 📝 Descrição do Projeto

O **WorkPlace Analytics** é uma solução de software desenvolvida em Python para atuar como o sistema de gestão e processamento de dados da **Estação Inteligente** (projeto de IoT/Edge Computing).

No contexto da **Global Solution - O Futuro do Trabalho**, este sistema foca na saúde, bem-estar e eficiência energética em ambientes de trabalho híbridos. Ele processa leituras de sensores (Temperatura, Umidade e Luminosidade), aplica regras de negócio para determinar o conforto ambiental e gera relatórios estatísticos para tomada de decisão.

---

## 🔌 Contextualização: Integração com Edge Computing

Este software é o "cérebro" que complementa o hardware da **Estação Inteligente**.

### Sobre a Solução de Edge (Hardware)
A Estação Inteligente utiliza um **ESP32** com sensores **DHT22** e **LDR** para monitoramento em tempo real. O hardware fornece feedback visual imediato através de LEDs:
* 🔴 **LED Vermelho:** Temperatura inadequada (< 22°C ou > 26°C).
* 💧 **Alerta de Umidade:** Monitoramento da qualidade do ar (< 40% ou > 70%).
* 🔵 **LED Azul:** Luminosidade inadequada (< 30% ou > 70%).
* 🟢 **LED Verde:** Ambiente Ideal.

### O Papel deste Software (Python)
Enquanto o Edge foca no alerta instantâneo, este script Python foca na **análise de dados**. Ele simula a recepção dos dados telemétricos, armazena o histórico de leituras e calcula índices de qualidade do ambiente, permitindo identificar padrões que afetam a produtividade a longo prazo.

---

## ⚙️ Funcionalidades Técnicas

O projeto atende aos requisitos técnicos da avaliação utilizando:

1. **Coleta de Dados:** Interface interativa para entrada de dados (simulando sensores).
2. **Processamento Inteligente:** Lógica de decisão encapsulada para classificação de status.
3. **Análise Estatística:** Uso de Dataframes para cálculos de média e percentuais.
4. **Relatórios Visuais:** Saída formatada com ícones e legendas intuitivas.
5. **UX (User Experience):** Limpeza de tela e feedbacks de carregamento.

---

## 📚 Documentação das Estruturas (Avaliação)

### 1. Estrutura de Entrada (`coletar_dados_usuario`)
Responsável pela interface com o usuário. Utiliza um laço `while True` para validar o número de leituras e um laço `for` para registrar cada conjunto de dados. Uso de `try-except` para evitar erros com entradas inválidas.

### 2. Encapsulamento Avançado (`classificar_estado`)
Uso de *nested functions*. A função `classificar_estado` está dentro de `processar_ambiente`, isolando a lógica de decisão dos limites ideais dos sensores.

### 3. Manipulação de Dados com Dataframe (`processar_ambiente`)
Os dados coletados são convertidos em um `DataFrame` Pandas, facilitando cálculos como médias, percentuais e criação de colunas derivadas.

### 4. Tomada de Decisão Inteligente
Uso de condicionais `if-elif-else` para determinar o status ambiental com ícones representativos.

### 5. Estrutura de Saída e Relatórios (`gerar_relatorio_final`)
Gera relatórios estatísticos incluindo médias e o índice de qualidade geral do ambiente.

---

## 🚀 Como Executar o Projeto

### Pré-requisitos
Python instalado + biblioteca `pandas`.

```bash
pip install pandas
```

### Execução

```bash
python workplace_analytics.py
```

---

## 👥 Autores

Projeto desenvolvido pelos alunos da FIAP para a Global Solution 2025:

- Vítor Silva Borsato — RM: 561805  
- João Pedro Godinho Passiani — RM: 561602  
- Gabriel Molinari Droppa — RM: 562082  

---

## 🔗 Links Relacionados

### 🧩 Simulador Wokwi



👉 *([Clique aqui](https://wokwi.com/projects/447543914345854977))*   



---



### 🎥 Vídeo de Demonstração



👉 *([Clique aqui](https://youtu.be/zVrM4IS7wL0))*  



---



### 📊 Link do ThingSpeak



👉 *([Clique aqui](https://thingspeak.mathworks.com/channels/3163570/private_show ))*  
