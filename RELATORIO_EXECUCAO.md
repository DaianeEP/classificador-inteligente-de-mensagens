# RELATÓRIO DE EXECUÇÃO

## Evolução por Nível

### Nível Básico

Foi desenvolvida uma aplicação em Python capaz de receber uma solicitação acadêmica, enviar a mensagem para um Large Language Model (LLM) institucional e apresentar ao usuário a categoria identificada.

Nesta etapa foram implementados:

- integração inicial com o LLM institucional;
- classificação semântica de mensagens;
- estrutura básica da API Flask;
- organização inicial do repositório GitHub;
- configuração das dependências do projeto.


### Nível Intermediário

A solução foi evoluída para melhorar sua organização, robustez e manutenção.

Foram adicionados:

- separação de responsabilidades entre os módulos;
- carregamento de configurações por variáveis de ambiente;
- tratamento de entrada vazia;
- tratamento de erros de comunicação;
- tratamento de indisponibilidade do LLM;
- tratamento de respostas inválidas ou vazias;
- arquivo `.env.example`;
- documentação ampliada;
- branch de desenvolvimento integrada por Pull Request.


### Nível Avançado

A solução foi preparada para reprodução por terceiros e validação mais completa.

Foram adicionados:

- configuração de timeout via variável de ambiente;
- registros (logs) da aplicação;
- teste automatizado com Pytest sem chamada real ao LLM;
- validação em ambiente Docker;
- validação na plataforma Devel LLM;
- documentação completa do processo de instalação e execução.


# Decisões Principais

## Decisão 1

### Decisão

Utilizar um LLM institucional para classificação das solicitações.

### Alternativa considerada

Classificação baseada em palavras-chave.

### Justificativa

A mesma solicitação pode ser escrita de diversas formas. O LLM permite compreender a intenção da mensagem sem depender de termos específicos.


## Decisão 2

### Decisão

Implementar a solução como API Flask.

### Alternativa considerada

Aplicação exclusivamente via terminal.

### Justificativa

A API facilita a integração futura com aplicações web e permitiu a publicação e os testes no ambiente Devel.


## Decisão 3

### Decisão

Utilizar variáveis de ambiente para configurações.

### Alternativa considerada

Definir parâmetros diretamente no código.

### Justificativa

Permite alterar configurações sem modificar o código-fonte e evita exposição de informações de configuração.


## Decisão 4

### Decisão

Utilizar Docker para empacotamento da aplicação.

### Alternativa considerada

Executar diretamente no ambiente do servidor.

### Justificativa

O Docker simplifica a publicação, aumenta a reprodutibilidade e foi compatível com a plataforma Devel.


# Testes e Resultados

| Teste | Entrada ou Situação | Resultado Esperado | Resultado Obtido |
|---------|--------------------|-------------------|------------------|
| Classificação válida | "Preciso solicitar meu histórico escolar" | Categoria Documentos | Sucesso |
| Entrada vazia | Campo texto vazio | Mensagem de erro informativa | Sucesso |
| JSON ausente | Requisição sem JSON | Mensagem de erro | Sucesso |
| Resposta simulada | Execução do pytest | Teste aprovado | 1 passed |
| Publicação no Devel | Endpoint `/classificar` | Classificação correta via LLM | Sucesso |
| Timeout e comunicação | Tratamento por exceções | Mensagem amigável | Implementado |


# Falhas e Limitações

## Problema Encontrado

Após a publicação da aplicação na plataforma Devel, as requisições realizadas não retornavam o resultado esperado.

### Como foi identificado

Foram realizados testes via navegador, análise dos logs da aplicação e posteriormente testes utilizando o Postman.

### Como foi tratado

Foi identificado que a plataforma havia atribuído uma nova porta pública após a recriação do container.

A URL utilizada nos testes foi atualizada para a nova porta disponibilizada.

### Resultado

A aplicação respondeu corretamente às requisições POST e retornou as classificações esperadas.


## Limitação Atual

A classificação permanece dependente da disponibilidade do LLM institucional.

Caso o serviço esteja indisponível, a aplicação não consegue gerar novas classificações.

O sistema trata essa situação exibindo mensagens compreensíveis ao usuário.


# Uso de IA no Desenvolvimento

## Ferramenta

Microsoft Copilot (GPT-5)

### Tarefa Delegada

- revisão de código;
- auxílio na documentação;
- revisão dos requisitos;
- apoio na criação dos testes;
- apoio na organização do projeto.

### Resultado Aproveitado

- melhorias no tratamento de erros;
- ajustes na documentação;
- revisão da estrutura dos arquivos;
- sugestões para os testes automatizados.

### Correções Realizadas

Todo código sugerido foi analisado, adaptado e validado antes da utilização.

Foram necessários ajustes de importação, estrutura de projeto e tratamento de exceções.

### Forma de Verificação

As alterações foram verificadas por:

- execução local;
- Pytest;
- Docker;
- publicação no ambiente Devel;
- testes via Postman.


# Reflexão Final

## Principal Aprendizado

A principal aprendizagem foi compreender o ciclo completo de desenvolvimento de uma solução baseada em IA, desde a implementação até a publicação e validação em ambiente real.


## Competência Mais Desenvolvida

Organização e integração de aplicações com modelos de linguagem utilizando Python, Flask, Docker e controle de versão com Git.


## Aspecto a Ser Aprimorado

Aprofundar conhecimentos sobre observabilidade, automação de testes e estratégias de implantação para aplicações baseadas em inteligência artificial.