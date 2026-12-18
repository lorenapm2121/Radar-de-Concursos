import requests
from getpass import getpass
from requests.exceptions import RequestException

token = getpass("Digite o token do bot do Telegram: ").strip()

url = f"https://api.telegram.org/bot{token}/getUpdates" # Token do bot

try:
    resposta = requests.get(url, timeout = 30) # 30 segundos no máximo para receber resposta
    dados = resposta.json()

    if dados["ok"]:
        for atualizacao in dados["result"]:
            if "message" in atualizacao:
                
                mensagem = atualizacao["message"]
                chat_id = mensagem["chat"]["id"]

                print("Chat ID: ", chat_id)
                print("Mensagem: ", mensagem.get("text"))

        if not dados["result"]:
            print("Nenhuma atualização encontrada.")
    
    else:
        print("Erro: ", dados["description"])


except (requests.RequestException, ValueError):
    print("Erro ao consultar a API do Telegram.")


