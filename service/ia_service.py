import google.generativeai as genai
import os
import re
from dotenv import load_dotenv

load_dotenv()

class IAService:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise Exception("A chave GEMINI_API_KEY não foi encontrada no arquivo .env.")

        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def limpar_markdown(self, texto):
        # Remove negrito/itálico (****, **, *)
        texto = re.sub(r"\*\*\*(.*?)\*\*\*", r"\1", texto)
        texto = re.sub(r"\*\*(.*?)\*\*", r"\1", texto)
        texto = re.sub(r"\*(.*?)\*", r"\1", texto)

        # Remove títulos markdown (#, ##, ###)
        texto = re.sub(r"^#{1,6}\s*", "", texto, flags=re.MULTILINE)

        # Remove listas (*, -, +)
        texto = re.sub(r"^[\-\*\+]\s*", "", texto, flags=re.MULTILINE)

        # Remove separadores (---)
        texto = re.sub(r"^-{3,}$", "", texto, flags=re.MULTILINE)

        # Remove espaços extras
        texto = re.sub(r"\n{2,}", "\n", texto)

        return texto.strip()

    def gerar_recomendacoes(self, perfil):
        prompt = f"""
Você é um orientador profissional especializado no futuro do trabalho.
Analise o perfil abaixo e gere uma orientação extremamente completa.

PERFIL:
Nome: {perfil.nome}
Idade: {perfil.idade}
Competências avaliadas (0 a 10):
{perfil.competencias}

Com base nesses dados, gere:

1) As 5 carreiras com maior potencial desse perfil (com explicação clara).
2) Pontos fortes detectados no perfil.
3) Áreas de melhoria importantes.
4) Uma trilha de aprendizado clara e objetiva de 30 dias.
5) Habilidades de futuro que essa pessoa deveria desenvolver.
6) Livros, cursos e ferramentas recomendadas.
7) Um resumo final motivacional.

Responda de forma direta, profissional e estruturada.
"""

        resposta = self.model.generate_content(prompt)

        texto = resposta.text if hasattr(resposta, "text") else str(resposta)

        # Remove markdown para ficar limpo no terminal
        texto_limpo = self.limpar_markdown(texto)

        return texto_limpo