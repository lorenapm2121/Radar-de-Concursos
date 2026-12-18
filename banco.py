import psycopg
from config import DB_PASSWORD

def conectar():
    conexao = psycopg.connect(
        host = "localhost",
        port = 5432,
        dbname = "radar_concursos",
        user = "postgres",
        password = DB_PASSWORD
    )

    return conexao

def salvar_edital(conexao, titulo, url, municipio):
    with conexao.cursor() as cursor:
        cursor.execute("""
            INSERT INTO editais (titulo, url, municipio) VALUES (%s, %s, %s)
            ON CONFLICT (url) DO NOTHING
            RETURNING id;
        """, (titulo, url, municipio))

        resultado = cursor.fetchone()

        return resultado is not None

if __name__ == "__main__":
    with conectar() as conexao:
        print("Conexão com banco de dados realizada com sucesso!")

def buscar_pendentes(conexao):
    with conexao.cursor() as cursor:

        cursor.execute("""
            SELECT id, titulo, url, municipio
            FROM editais
            WHERE notificacoes_pendentes = TRUE
            ORDER BY id;
        """)

        return cursor.fetchall()

def marcar_notificacao(conexao, id_edital): # Telegram confirma a entrega da mensagem
    with conexao.cursor() as cursor:

        cursor.execute("""
            UPDATE editais
            SET notificacoes_pendentes = FALSE
            WHERE id = %s;
        """, (id_edital,))
        
