import requests
from coletor import fontes, coletar_editais
from config import TELEGRAM_TOKEN, TELEGRAM_CHAT_ID
from notificador import enviar_mensagem
from banco import (
    buscar_pendentes,
    conectar,
    salvar_edital,
    marcar_notificacao
)

with conectar() as conexao:

    # Coletar e armazenar editais

    for municipio, url in fontes.items():

        print(f"\nMonitorando {municipio}...")
        print("=" * 50)

        try:
            editais = coletar_editais(municipio, url)

        except requests.RequestException as erro:
            print("Falha na coleta:", type(erro).__name__)
            continue

        print("Publicações encontradas:", len(editais))

        for titulo, endereco, cidade in editais:

            novo = salvar_edital(
                conexao,
                titulo,
                endereco,
                cidade
            )

            if novo:
                print("EDITAL INÉDITO!!!")
                print(titulo)
                print(endereco)

            else:
                print("Edital já cadastrado:", titulo)

            print("-" * 50)

    conexao.commit()


    # Buscar notificações pendentes

    pendentes = buscar_pendentes(conexao)

    if pendentes:
        token = TELEGRAM_TOKEN
        chat_id = TELEGRAM_CHAT_ID

        for id_edital, titulo, endereco, municipio in pendentes:
            mensagem = ( 
                f"🚨 NOVO EDITAL ENCONTRADO!\n\n" 
                f"Município: {municipio}\n" 
                f"Edital: {titulo}\n\n" 
                f"Link: {endereco}" 
            ) 
            
            enviado = enviar_mensagem( 
                token, 
                chat_id, 
                mensagem 
            ) 
            
            if enviado: 
                marcar_notificacao(conexao, id_edital) 
                conexao.commit() 
                print("Notificação enviada:", titulo) 
                
            else: 
                print("Falha ao enviar:", titulo) 
                
    else: 
        print("Nenhuma notificação pendente.")

        