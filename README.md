# Concatenador de Vídeos Criativos

Este é um projeto em Python para automatizar a criação de criativos (anúncios) em vídeo, combinando diferentes ganchos, corpos e CTAs (Call to Actions). O sistema gera todas as combinações possíveis entre as pastas selecionadas, facilitando a criação de dezenas de variações de anúncios em poucos segundos.

## 🚀 Funcionalidades

- **Combinação Automática:** Gera todas as variações possíveis de Gancho + Corpo + CTA.
- **Interface Gráfica (GUI):** Fácil de usar, com seleção de pastas via interface moderna (CustomTkinter).
- **Processamento Via FFmpeg:** Garante alta qualidade e rapidez na concatenação dos vídeos.
- **Aceleração Automática:** Os vídeos finais são processados com uma leve aceleração (1.2x) para manter o engajamento.

## 📋 Pré-requisitos

Antes de começar, você precisará ter instalado em sua máquina:
- [Python 3.8+](https://www.python.org/downloads/)
- [FFmpeg](https://ffmpeg.org/download.html) (Geralmente instalado automaticamente via dependências, mas recomendado ter no sistema).

## 🔧 Instalação

1. **Clone o repositório** (ou baixe os arquivos):
   ```bash
   git clone https://github.com/seu-usuario/concatenador-criativos-python.git
   cd concatenador-criativos-python
   ```

2. **Crie um ambiente virtual** (Opcional, mas recomendado):
   ```bash
   python -m venv venv
   ```
   Ative o ambiente:
   - No Windows: `venv\Scripts\activate`
   - No Linux/Mac: `source venv/bin/activate`

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Como Usar

1. **Prepare suas pastas:**
   Crie três pastas ou organize seus vídeos de:
   - **Ganchos:** Vídeos curtos iniciais.
   - **Corpos:** O conteúdo principal do anúncio.
   - **CTAs:** O encerramento com a chamada para ação.

2. **Execute o programa:**
   ```bash
   python main.py
   ```

3. **Na Interface:**
   - Clique nos botões "Selecionar" para escolher as pastas de **Gancho**, **Corpo** e **CTA**.
   - Escolha uma **Pasta de Saída** onde os vídeos gerados serão salvos.
   - Clique em **"Iniciar Processamento"**.

4. **Resultado:**
   O programa processará cada combinação e salvará na pasta de destino com nomes identificando quais partes foram usadas (ex: `gancho1_corpo2_cta1.mp4`).

## 🛠️ Tecnologias Utilizadas

- **Python:** Linguagem base.
- **CustomTkinter:** Para a interface visual moderna e responsiva.
- **FFmpeg / MoviePy:** Para manipulação e renderização de vídeos.

## 📂 Estrutura de Arquivos

- `main.py`: Ponto de entrada da aplicação.
- `gui.py`: Contém toda a lógica da interface gráfica.
- `concatenador.py`: Lógica principal de combinação e processamento de vídeos.
- `requirements.txt`: Lista de dependências do projeto.

---
Desenvolvido para automatizar e escalar a produção de criativos de alta performance.
