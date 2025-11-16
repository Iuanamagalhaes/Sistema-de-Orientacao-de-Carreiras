# importa bibliotecas necessárias para usar a API do gemini e variáveis de ambiente
import google.generativeai as genai
import os
from dotenv import load_dotenv

# carrega variáveis do arquivo .env
load_dotenv()

class IAService:
    # inicializa o serviço conectando a API
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise Exception("A chave GEMINI_API_KEY não foi encontrada no arquivo .env.")

        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    # gera recomendações profissionais usando ia
    def gerar_recomendacoes(self, perfil):
        prompt = f"""
Você é um orientador profissional especializado no futuro do trabalho.
Analise o perfil abaixo e gere uma orientação concisa e completa.

Perfil:
Nome: {perfil.nome}
Idade: {perfil.idade}
Competências avaliadas (0 a 10):
{perfil.competencias}

Com base nesses dados, gere:

1) As carreiras com maior potencial desse perfil (com explicação clara).
2) Pontos fortes detectados no perfil.
3) Áreas de melhoria importantes.
4) Uma trilha de aprendizado clara e objetiva.
5) Habilidades de futuro que essa pessoa deveria desenvolver.
6) Livros, cursos e ferramentas recomendadas.

Importante:
Não use Markdown.
Não use negrito, itálico, listas com *, -, + ou números seguidos de ponto.
Não use títulos iniciando com #.
Responda apenas em texto puro, usando parágrafos comuns.

Responda de forma direta, profissional e estruturada.
"""

        resposta = self.model.generate_content(prompt)

        # garante que o texto retornado esteja no formato adequado
        texto = resposta.text if hasattr(resposta, "text") else str(resposta)

        return texto