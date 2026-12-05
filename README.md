# Classificador Inteligente de Mensagens

## Descrição

Projeto desenvolvido para a etapa **P0** da capacitação [TrendsIA Sistemas Agentes](https://github.com/DaianeEP/trendsia-sistemas-agentes).

O objetivo é utilizar Inteligência Artificial para classificar automaticamente solicitações acadêmicas em categorias pré-definidas, interpretando o contexto e a intenção da mensagem sem depender exclusivamente de palavras-chave.

O projeto foi desenvolvido para utilização de um Large Language Model (LLM) na classificação semântica de solicitações acadêmicas. A arquitetura da aplicação foi estruturada para integração com modelos de IA disponibilizados pelo ambiente da capacitação (Devel), permitindo a classificação das mensagens com base na intenção do usuário levando em consideração os diferentes contextos para uma mesma solicitação.


## Problema Escolhido

Instituições de ensino recebem diariamente um grande volume de solicitações acadêmicas relacionadas a documentos, matrícula, questões financeiras, dúvidas pedagógicas e justificativas de ausência.

O tratamento manual dessas solicitações pode gerar atrasos, erros de encaminhamento e aumento do tempo de atendimento.

Este projeto tem como objetivo automatizar a classificação inicial dessas mensagens para auxiliar o processo de triagem e encaminhamento.


## Público-Alvo

A solução foi desenvolvida para apoiar:

- Instituições de ensino;
- Equipes de atendimento acadêmico;
- Setores administrativos;
- Centrais de relacionamento com estudantes.

O sistema auxilia na identificação rápida da categoria correta para cada solicitação recebida.


## Justificativa para Utilização de um LLM

A classificação de solicitações acadêmicas depende da interpretação da intenção do usuário e não apenas da identificação de palavras específicas, pois uma mesma solicitação pode aparecer de formas distintas.

Um modelo de linguagem permite identificar o significado da mensagem mesmo quando diferentes formas de escrita são utilizadas.

Por exemplo:

- "Preciso do meu histórico escolar."
- "Gostaria de solicitar meu histórico."
- "Como consigo um comprovante das disciplinas cursadas?"
- "Preciso de um comprovante de escolaridade."


Todas as mensagens acima podem ser classificadas corretamente como **Documentos**, mesmo utilizando palavras diferentes.

Por esse motivo, um LLM é mais adequado do que uma abordagem baseada exclusivamente em palavras-chave ou regras fixas.


## Funcionamento da Solução

O usuário envia uma mensagem para o endpoint de classificação.

A aplicação:

1. Recebe a mensagem enviada.
2. Valida os dados recebidos.
3. Monta um prompt para o modelo de linguagem.
4. Envia a solicitação ao LLM institucional.
5. Recebe a classificação da mensagem.
6. Retorna o resultado para o usuário em formato JSON.

Fluxo simplificado:

```text
Mensagem
   ↓
Validação
   ↓
Prompt
   ↓
LLM
   ↓
Classificação
   ↓
Resposta JSON
```


## Categorias

- **Pedagógico:** Dúvidas sobre aulas, notas, professores e conteúdo.
- **Financeiro:** Boletos, mensalidades, bolsas e negociações.
- **Documentos:** Histórico escolar, declarações, certificados e atestados de matrícula e conclusão.
- **Matrícula:** Inscrição, rematrícula, trancamento e transferência.
- **Justificativa de Ausência:** Atestados médico e abono de faltas.
- **Outros:** Solicitações gerais que exigem triagem humana.


## Tecnologias

- **Linguagem:** Python
- **Framework Web:** Flask
- **Comunicação HTTP:** Requests
- **Modelos de IA:** Qwen 3.5 (LLM Institucional)
- **Integração com IA:** OpenAI SDK
- **Infraestrutura:** Docker
- **Versionamento:** Git e GitHub
- **Testes:** Pytest


## Ambiente Utilizado

- Python 3.15.2
- Flask
- OpenAI
- Requests
- Pytest


## Estrutura do Projeto

```text
classificador-inteligente-de-mensagens/
├── src/
│   ├── app.py
│   ├── config.py
│   └── llm.py
│
├── tests/
│   ├── __init__.py
│   └── test_llm.py
│
├── .env.example
├── .dockerignore
├── .gitignore
├── Dockerfile
├── README.md
└── requirements.txt
```


## Descrição da Estrutura

### src/

Contém o código-fonte principal da aplicação.

- **app.py:** API Flask responsável pelos endpoints da aplicação.
- **llm.py:** integração com o LLM institucional e classificação das mensagens.
- **config.py:** gerenciamento das configurações e variáveis de ambiente.

### tests/

Contém os testes automatizados do projeto.

- **test_llm.py:** valida o comportamento da geração de prompts.

### Arquivos de Configuração

- **.env.example:** modelo de variáveis de ambiente.
- **.dockerignore:** arquivos ignorados durante a criação da imagem Docker.
- **.gitignore:** arquivos ignorados pelo Git.
- **Dockerfile:** define a construção da imagem Docker.
- **requirements.txt:** dependências do projeto.
- **README.md:** documentação do projeto.


## Instalação

Clone o repositório:

```bash
git clone https://github.com/DaianeEP/classificador-inteligente-de-mensagens.git
```

Acesse a pasta do projeto:

```bash
cd classificador-inteligente-de-mensagens
```

Instale as dependências:

```bash
pip install -r requirements.txt
```


## Configuração do LLM

O projeto utiliza variáveis de ambiente para configurar a integração com o modelo.

Arquivo `.env.example`:

```env
LLM_API_URL=https://llm-internal.softex:9001/v1
LLM_MODEL=qwen3.5:9b-q4_K_M
LLM_TIMEOUT=30
```

### Configurações disponíveis

| Variável | Descrição |
|-----------|------------|
| LLM_API_URL | Endpoint do serviço LLM |
| LLM_MODEL | Modelo utilizado |
| LLM_TIMEOUT | Tempo limite da requisição (segundos) |

As configurações podem ser alteradas sem modificar o código-fonte da aplicação.


## Execução da Aplicação

Execute:

```bash
python src/app.py
```

A aplicação ficará disponível em:

```text
http://localhost:8080
```


## Endpoint de Status

Acesse:

```text
http://localhost:8080
```

Resposta:

```json
{
  "status": "online",
  "projeto": "Classificador Inteligente de Mensagens"
}
```


## Endpoint de Classificação

### Requisição

```http
POST /classificar
```

Exemplo:

```json
{
  "texto": "Preciso solicitar meu histórico escolar"
}
```

### Resposta

```json
{
  "categoria": "Documentos",
  "mensagem": "Preciso solicitar meu histórico escolar"
}
```


## Exemplo de Uso

### Entrada

```json
{
  "texto": "Preciso solicitar meu histórico escolar"
}
```

### Saída

```json
{
  "categoria": "Documentos",
  "mensagem": "Preciso solicitar meu histórico escolar"
}
```


## Executar com Docker

Construir a imagem:

```bash
docker build -t classificador-inteligente .
```

Executar o container:

```bash
docker run -p 8080:8080 classificador-inteligente
```

A aplicação ficará disponível em:

```text
http://localhost:8080
```


## Testes

### Teste Simulado

Executar:

```bash
pytest
```

Resultado esperado:

```text
1 passed
```

O teste valida a construção do prompt sem realizar chamadas reais ao LLM.

### Teste Real

A aplicação foi validada no ambiente Devel LLM utilizando o modelo institucional.

Os testes foram executados por meio do Postman utilizando requisições HTTP para o endpoint /classificar.

Exemplo validado:

Entrada:

```json
{
  "texto": "Preciso solicitar meu histórico escolar"
}
```

Saída:

```json
{
  "categoria": "Documentos",
  "mensagem": "Preciso solicitar meu histórico escolar"
}
```


## Observação sobre Credenciais

O LLM institucional utilizado neste projeto não exige autenticação individual por chave de API para funcionamento no ambiente disponibilizado pela capacitação.

Por esse motivo, os cenários de credencial ausente e credencial inválida não foram reproduzidos com uma credencial real, conforme permitido pelo enunciado.

Entretanto, a aplicação implementa tratamento para configurações ausentes, configurações inválidas e falhas de comunicação com o serviço.


## Tratamento de Erros

A aplicação trata situações previsíveis como:

- entrada vazia;
- JSON ausente;
- configuração ausente;
- configuração inválida;
- indisponibilidade do LLM;
- falha de comunicação;
- timeout;
- resposta vazia;
- resposta inesperada.

Mensagens amigáveis são retornadas ao usuário sempre que possível.


## Logs

A aplicação registra eventos básicos de execução para facilitar a observação do comportamento do sistema.

Os registros não armazenam:

- credenciais;
- tokens;
- chaves;
- dados pessoais;
- conteúdo sensível desnecessário.


## Limites do Projeto

Esta solução realiza apenas a classificação de mensagens.

Não realiza:

- envio automático de respostas;
- decisões acadêmicas;
- concessão de benefícios;
- armazenamento de solicitações;
- processamento de documentos.

O objetivo é exclusivamente apoiar a triagem inicial das mensagens.


## Limitações Conhecidas

- A classificação depende da disponibilidade do LLM institucional.
- O tempo de resposta pode variar conforme a carga do ambiente.
- O sistema retorna apenas uma categoria por solicitação.
- Mensagens ambíguas podem exigir validação humana.
- A precisão depende da qualidade da resposta gerada pelo modelo.


## Validação em Ambiente Limpo

A aplicação foi validada em:

- ambiente virtual Python (.venv);
- imagem Docker reconstruída;
- ambiente Devel LLM.

Problema identificado durante a validação:

- alteração automática da porta pública após recriação do container na plataforma.

Correção aplicada:

- atualização da URL utilizada nos testes do Postman para a nova porta disponibilizada pelo ambiente.


## Status do Projeto

✅ Projeto publicado no GitHub

✅ Docker configurado e validado

✅ Aplicação implantada no Devel LLM

✅ Integração com o LLM institucional concluída

✅ Endpoint `POST /classificar` implementado

✅ Classificação semântica funcional

✅ Testes automatizados implementados

✅ Branch de desenvolvimento integrada via Pull Request

✅ Nível Básico concluído

✅ Nível Intermediário concluído

✅ Nível Avançado concluído


## Vídeo de Demonstração

O vídeo de demonstração da aplicação pode ser acessado no link abaixo: 

https://www.youtube.com/watch?v=z842P9SBubE


## Autora

**Daiane Eleutério Pereira** - Bacharelando em Inteligência Artificial (UNIVESP) | AWS Certified Cloud Practitioner
[LinkedIn](https://www.linkedin.com/in/daianeep/) [GitHub](https://github.com/DaianeEP/)