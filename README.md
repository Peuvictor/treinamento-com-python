# 🐍 Treinamento Python: Automação, Dados e Machine Learning

Este repositório consolida a aplicação prática de **Python** em três cenários reais de negócio. O objetivo estrutural foi aplicar conceitos de engenharia de software (Modularidade, DRY e Pipelines) a scripts que tradicionalmente são escritos de forma procedural, expandindo o meu arsenal técnico para além do desenvolvimento back-end tradicional.

## 🏗️ Arquitetura do Repositório

O projeto está dividido em três pilares independentes, cada um focado numa dor de negócio específica:

### 1. Automação de Processos (`/01-automacao`)
Simulação de um *Job* de rotina para cadastro massivo de produtos em sistemas legados sem API.
* **Problema:** Trabalho manual, repetitivo e suscetível a erros de digitação.
* **Solução:** Script estruturado com **PyAutoGUI** e **Pandas**. O código foi refatorado para isolar configurações globais, extrair a lógica de login para funções específicas e criar loops inteligentes de preenchimento de formulários, lidando com valores nulos de forma segura.
* **Stack:** `Python`, `PyAutoGUI`, `Pandas`.

### 2. Análise de Dados e ETL (`/02-analise-dados`)
Mini-pipeline analítico focado em inteligência de negócio e identificação de *Churn* (cancelamento de clientes).
* **Problema:** Uma base de 800 mil clientes com alta taxa de cancelamento e motivos desconhecidos.
* **Solução:** Criação de um fluxo de **Extração, Transformação e Carga (ETL)** num Jupyter Notebook. Os dados ruidosos foram limpos e processados. Utilizou-se o **Plotly** para gerar visualizações interativas em lote, identificando padrões críticos (ex: contratos mensais e excesso de chamadas para o suporte).
* **Stack:** `Jupyter Notebook`, `Pandas`, `Plotly`.

### 3. Machine Learning (`/03-machine-learning`)
Implementação de modelos preditivos para avaliar o risco de crédito de clientes bancários.
* **Problema:** Necessidade de classificar automaticamente novos clientes em perfis de score de crédito (Ruim, Ok, Bom).
* **Solução:** Pipeline de inteligência artificial com **Scikit-Learn**. Os dados de texto foram normalizados (`LabelEncoder`). A base foi dividida entre treino e teste (70/30) para evitar o sobreajuste (*overfitting*). Os algoritmos **Random Forest** e **KNN** competiram entre si, sendo o modelo vencedor aplicado para prever o score de novos clientes.
* **Stack:** `Scikit-Learn` (RandomForestClassifier, KNeighborsClassifier, accuracy_score).

---

## 🚀 Como Executar

### Pré-requisitos
* **Python 3.12+** instalado.
* Recomenda-se a utilização de um **Ambiente Virtual (`venv`)** para isolar as dependências.

### Instalação das Dependências

Para a Automação (Necessário ambiente Windows para controlo de interface gráfica):
```powershell
python -m pip install pyautogui pandas
