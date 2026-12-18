# Radar de Concursos Públicos

## Conceito do Projeto

O presente projeto surgiu do desejo de auxiliar pessoas que buscam seguir carreira em concursos públicos. Nesse contexto, a procura por abertura de editais mostra-se trabalhosa, tanto pela inscontância da organização dos sites de cada município, quanto pela grande quantidade de regiões que precisam ser monitoradas. Dessa forma, este projeto consiste em um sistema que automatiza a procura de novos concursos nos sites desejados, guarda as informações coletadas em um banco de dados e envia notificações sobre os editais inéditos via Telegram.

## Pré-requisitos e recursos utilizados

As tecnologias utilizadas foram:

- Python: linguagem de programação principal do sistema;
- Requests (biblioteca externa): comunicação HTTP entre servidor e API do Telegram;
- BeautifulSoup (biblioteca externa): separação e interpretação dos elementos HTML das páginas;
- PostgreSQL: sistema gerenciador de banco de dados relacional (SGBD) responsáel pelo armazenamento dos editais encontrados e gerenciamento de notificações a enviar;
- Psycopg (biblioteca externa): comunicação entre Python e o SGBD PostgreSQL;
- Telegram Bot API: interface oferecida pelo Telegram que permite a criação do bot responsável pelas notificações e sua conexão com o programa;
- Python-dotenv (biblioteca externa): carregamento de credenciais no arquivo .env e seu ocultamento para evitar que sejam escritas no código-fonte;
- pgAdmin4: interface gráfica do PostgreSQL para criação e manipulação do banco de dados;
- Grok Build (antigo Cursor): IDE de programação;
- Windows 11: sistema operacional utilizado;
- Sistema Android: sistema utilizado para suportar o aplicativo Telegram.

## Passo a passo

### 1. Pré-requisitos

- Python 3 e `pip` instalados. 
- PostgreSQL em execução.
- Acesso à internet.
- Uma conta no Telegram e um bot configurado.
- pgAdmin (opcional) ou outro cliente SQL para administrar o banco.

### 2. Instalar as dependências

Abra o terminal na pasta do projeto. Recomenda-se utilizar um ambiente virtual:

python -m venv .venv

No Windows (PowerShell):

.\.venv\Scripts\Activate.ps1

No Linux ou macOS:

source .venv/bin/activate

Instale as bibliotecas utilizadas pelos arquivos atuais:

python -m pip install requests beautifulsoup4 "psycopg[binary]" python-dotenv

### 3. Configurar o PostgreSQL

Crie o banco de dados em uma conexão administrativa (no caso do PostgreSQL, foi utilizada a ferramenta PgAdmin4):

CREATE DATABASE radar_concursos;

Conecte-se ao banco `radar_concursos` e, para uma instalação nova, execute o SQL abaixo. 

CREATE TABLE editais (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    titulo TEXT NOT NULL,
    url TEXT NOT NULL UNIQUE,
    municipio VARCHAR(100) NOT NULL,
    data_coleta TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    notificacoes_pendentes BOOLEAN NOT NULL DEFAULT TRUE
);

A conexão em `banco.py` utiliza os seguintes parâmetros:

Host `localhost` 
Porta  `5432` 
Banco `radar_concursos` 
Usuário `postgres` 
Senha Variável `DB_PASSWORD` 

Caso seu ambiente utilize outros parâmetros, ajuste a função `conectar()` em `banco.py`.

### 4. Configurar o bot do Telegram

1. Abra o Telegram e procure o bot oficial [@BotFather](https://t.me/BotFather).
2. Utilize o comando `/newbot` e siga as instruções para criar um bot.
3. Guarde o token fornecido em local privado.
4. Abra a conversa com o novo bot, execute `/start` e envie uma mensagem.
5. Execute o script abaixo e informe o token quando solicitado:

python receptorDeID.py

O script consulta `getUpdates` e exibe o Chat ID das mensagens encontradas. Copie o ID correspondente ao chat que deverá receber os alertas. Se não houver atualizações, envie outra mensagem ao bot e repita o teste.

### 5. Configurar as variáveis de ambiente

Crie um arquivo chamado `.env` na mesma pasta de `config.py`, utilizando os nomes abaixo:

DB_PASSWORD="SUA_SENHA_DO_POSTGRESQL"
TELEGRAM_TOKEN="SEU_TOKEN_DO_BOT"
TELEGRAM_CHAT_ID="SEU_CHAT_ID"

Substitua os valores de exemplo pelas suas credenciais.

Para não publicar o arquivo `.env`, recomenda-se criar um `.gitignore` com:

.env
.venv/
__pycache__/
*.pyc

## Como executar

Para testar a conexão com o PostgreSQL:

python banco.py

Para testar o envio de uma mensagem pelo Telegram, informando o token e o Chat ID manualmente:

python notificador.py

Para executar o sistema completo:

python main.py

A cada execução, o programa percorre os sites cadastrados no arquivo coleta.py, apresenta a quantidade de publicações encontradas, insere URLs que ainda não estão presentes no banco de dados e envia as notificações pendentes. Caso haja problemas no envio das notificações, elas serão marcadas como pendentes.

### Exemplo de mensagem

🚨 NOVO EDITAL ENCONTRADO!

Município: Sorocaba
Edital: Edital de abertura - EXEMPLO

Link: https://exemplo.com.br/edital.pdf

## Sites cadastrados para coleta

Nesta versão, constam apenas 5 sites de busca por concursos, classificados por município: Sorocaba, Itu, Salto, Indaiatuba e Jundiaí.

## Estrutura do projeto

radar_concursos/
├── main.py
├── coletor.py
├── banco.py
├── notificador.py
├── receptorDeID.py
├── config.py
└── README.md

`main.py` Coordena a coleta, o armazenamento e o processamento das notificações pendentes.
`coletor.py` Define as fontes, acessa as páginas, filtra os links e retorna os registros coletados. 
`banco.py` Estabelece a conexão com o PostgreSQL, insere editais inéditos, verifica se existem registros cujas notificações ainda não foram enviadas e atualiza o estado das notificações.
`notificador.py` Envia mensagens pela Telegram Bot API e trata erros de comunicação e de interpretação da resposta.
`receptorDeID.py` Consulta o Chat ID do usuário do Telegram.
`config.py` Carrega as credenciais do banco de dados e do Telegram a partir das variáveis de ambiente, para que não seja necessário inseri-las a cada exeução do programa.

## Limitações/problemas conhecidos

- Foi identificada uma instabilidade no envio de notificações via Telegram em situações de oscilação de Internet; os editais seguem sendo guardados no banco de dados à espera de uma nova execução para que as notificações pendentes sejam enviadas.
- O sistema não filtra a data dos concursos, portanto editais já obsoletos são integrados ao banco de dados.
- O programa sempre imprime no terminal a mensagem de "Edital já cadastrado" para cada link encontrado em sua busca e que já foi armazenado no banco de dados, tornando a interface do terminal repetitiva.
- Esta versão não possui ferramenta que permite uma execução contínua, portanto o sistema realiza apenas uma rodada de busca.

## Autor

Lorena Pereira Maróstica (GitHub: https://github.com/lorenapm2121)

## Próximos passos

- Adicionar mais filtros para armazenar apenas editais atuais.
- Implementar mais colunas na tabela do banco de dados para coletar mais informações dos editais e disponibilizá-las nas notificações.
- Criar ferramenta para execução contínua do programa, que fará a busca e coleta de dados a cada intervalo de tempo programado.
- Melhorar sistema de identificação de erros.
- Remover funções de impressão repetitiva no terminal.

## Imagens

A seguir, algumas imagens que mostram o funcionamento do sistema.

![Sistema encontra editais não armazenados em coletas anteriores (saída do terminal)](imagensREADME/terminalEditalInedito.jpeg)

![Sistema encontra editais já identificados em coletas anteriores (saída do terminal)](imagensREADME/terminalEditalJaCadastrado.jpeg)

![Confirmação do envio das notificações e número do protocolo HTTP (saída do terminal)](imagensREADME/terminalNotificacaoEnviada.jpeg)

![Tabela de armazenamento de editais, parte 1 (PostgreSQL)](imagensREADME/tabelaeditais1.jpeg)

![Tabela de armazenamento de editais, parte 2 (PostgreSQL)](imagensREADME/tabelaseditais2.jpeg)

![Captura de tela da notificação do Telegram (Android)](imagensREADME/print_notificacao.jpeg)

![Captura de tela do chat do Telegram bot Radar de Concursos (Android)](imagensREADM/print_chat.jpeg)

## Repositório

Este projeto conta com seu próprio repositório na plataforma GitHub, presente no link:

https://github.com/lorenapm2121/Radar-de-Concursos


