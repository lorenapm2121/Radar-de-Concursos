import requests
from getpass import getpass
from requests.exceptions import RequestException, JSONDecodeError

def enviar_mensagem(token, chat_id, mensagem):
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    parametros = {
        "chat_id": chat_id,
        "text": mensagem
    }

    try:
        resposta = requests.get(
        url,
        params=parametros,
        timeout=15
)

        print("Código HTTP:", resposta.status_code)
        dados = resposta.json()

        if dados["ok"]:
            return True

        else:
            print("Erro do Telegram:", dados.get("description"))
            return False

    except JSONDecodeError:
        print("A resposta não é um JSON válido.")
        return False

    except RequestException as erro:
        print("Tipo do erro:", type(erro).__name__)
        return False

    except ValueError:
        print("Erro ao interpretar a resposta do JSON.")
        return False

if __name__ == "__main__":
    token = getpass("Digite o token do bot do Telegram: ").strip() ## .strip() remove espaços nas laterais do texto
    chat_id = input("Digite seu Chat ID: ").strip()
    mensagem = "Olá para você! O Radar de Concursos está funcionando! :)"
    enviado = enviar_mensagem(token, chat_id, mensagem)

    if enviado:
        print("Mensagem enviada com sucesso!")
    else:
        print("Erro ao enviar a mensagem.")

