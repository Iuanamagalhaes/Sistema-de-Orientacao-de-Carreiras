# **FUTURE AT WORK – Sistema de Orientação de Carreiras**

## **Descrição do Projeto**

**Future at Work** é um sistema de orientação profissional baseado em inteligência artificial.
Ele analisa o perfil do usuário — incluindo idade e competências avaliadas — e gera recomendações de carreira, trilhas de aprendizado, pontos fortes, áreas de melhoria e sugestões de desenvolvimento profissional.

A aplicação combina:

* **Análise clássica** baseada em competências e compatibilidade.
* **Análise inteligente (IA)** usando o modelo *Gemini* da Google.
* Interface em terminal simples e objetiva.
* Estrutura modular com classes organizadas em camadas (**model**, **service**, **interface**).

O propósito do projeto é ajudar estudantes e profissionais a entenderem melhor suas competências e visualizarem caminhos possíveis para seu futuro no trabalho.

---

## **Instruções de Execução**

### **1. Clonar o repositório**

```bash
git clone https://github.com/Iuanamagalhaes/Sistema-de-Orientacao-de-Carreiras.git
```

### **2. Criar o ambiente virtual (opcional, mas recomendado)**

```bash
python -m venv venv
source venv/bin/activate     # Linux/Mac
venv\Scripts\activate        # Windows
```

### **3. Instalar dependências**

```bash
pip install -r requirements.txt
```

### **4. Configurar variáveis de ambiente**

Crie um arquivo chamado **.env** na raiz do projeto:

```
GEMINI_API_KEY=sua_chave_aqui
```

A chave pode ser obtida em:
[https://aistudio.google.com/](https://aistudio.google.com/)

### **5. Executar o projeto**

```bash
python main.py
```

---

## **Estrutura de Arquivos e Classes**

```
future-at-work/
│
├── assets/                  # Imagens utilizadas no projeto
│
├── interface/
│   └── menu.py              # Interface principal no terminal
│
├── model/
│   └── carreira.py          # Classe de carreira + cálculo de compatibilidade
│   ├── competencia.py       # Estrutura de competência individual
│   ├── perfil.py            # Perfil do usuário + competências
│   ├── pessoa.py            # Classe base com nome e idade
│
├── service/
│   ├── analisador.py        # Gera recomendações clássicas e por IA
│   └── bade_de_dados.py     # Armazena e carrega perfis em memória
│   ├── ia_service.py        # Conexão com a API Gemini
│
├── main.py                  # Ponto de entrada do sistema
├── requirements.txt         # Dependências do projeto
└── .env                     # Chave da API
```

### **Principais Classes**

| Classe          | Função                                           |
| --------------- | ------------------------------------------------ |
| **Pessoa**      | Representa uma pessoa com nome e idade.          |
| **Perfil**      | Guarda competências e converte para dicionário.  |
| **Competencia** | Modela uma competência específica.               |
| **Carreira**    | Calcula compatibilidade entre carreira e perfil. |
| **Analisador**  | Retorna as melhores carreiras e chama IA.        |
| **IAService**   | Integração com o Gemini Google API.              |
| **Menu**        | Interface de interação com o usuário.            |

---

## **Demonstração (prints do funcionamento)**

### **Tela inicial**

![Tela Inicial](assets/menu-principal.png)

### **Criação de perfil**

![Criação de Perfil](assets/criacao-perfil.png)

### **Análise Inteligente (IA)**

![Análise da IA](assets/analise-perfil.png)

### **Perfil salvo**

![Visualizar Perfil](assets/visualizar-perfil-salvo.png)

---

## **Dependências**

Constam no arquivo `requirements.txt`:

```
google-generativeai
python-dotenv
```

Essas bibliotecas permitem:

* Conexão com o modelo Gemini da Google.
* Carregar variáveis de ambiente de forma segura.
