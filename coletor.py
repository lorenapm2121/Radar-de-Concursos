
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


fontes = {
    "Sorocaba": "https://recursoshumanos.sorocaba.sp.gov.br/destaques/concursos/",
    "Votorantim": "https://institutoavancasp.org.br/concursos/municipios/votorantim",
    "Itu": "https://itu.sp.gov.br/tag/concurso-publico/",
    "Indaiatuba": "https://www.indaiatuba.sp.gov.br/administracao/rh/concurso-publico/",
    "Jundiaí": "https://www.acheconcursos.com.br/concurso-jundiai-sp"
}


def coletar_editais(municipio, url):

    resposta = requests.get(url, timeout=30)
    resposta.raise_for_status()

    soup = BeautifulSoup(resposta.text, "html.parser")
    links = soup.find_all("a", href=True)

    editais = []

    for link in links:

        titulo = link.get_text(" ", strip=True)
        endereco = urljoin(resposta.url, link["href"])

        texto = titulo.lower()
        relevante = False

        if municipio == "Sorocaba":

            relevante = "abertura" in texto and "edital" in texto

        elif municipio == "Votorantim":

            relevante = texto == "edital"

            if relevante:
                titulo = "Concurso - " + endereco.rstrip("/").split("/")[-1]

        elif municipio == "Itu":

            relevante = "abre" in texto and "concurso público" in texto

        elif municipio == "Indaiatuba":

            relevante = (
                texto == "editais e publicações"
                and "/informacoes-gerais/" in endereco
            )

            if relevante:
                linha = link.find_parent("tr")

                if linha and linha.find("td"):
                    titulo = "Concurso " + linha.find("td").get_text(strip=True)
                else:
                    titulo = "Concurso - " + endereco.rstrip("/").split("informacoes-gerais/")[-1]
        
        elif municipio == "Jundiaí":

            linha = link.find_parent("tr")

            if linha:
                celulas = linha.find_all("td")

                if len(celulas) == 3:
                    relevante = (
                        celulas[2].get_text(strip=True).lower() == "edital"
                        and link is celulas[1].find("a", href=True)
                    )

        if relevante:

            editais.append(
                (titulo, endereco, municipio)
            )

    return editais
