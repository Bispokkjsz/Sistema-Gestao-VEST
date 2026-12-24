
# V’ÉST | Sistema de Gestão

Sistema de gestão desenvolvido para a V’ÉST, empresa do segmento
de moda e vestuário com serviço de delivery, como parte do Projeto
Integrador do curso técnico de Desenvolvimento de Sistemas
do SENAI Jandira.

Desenvolvido por André Luis Vaz Bispo, integrante da equipe
Phoenix Dev e responsável pelo desenvolvimento do sistema de gestão.

## Sobre o projeto

A V’ÉST contratou a equipe Phoenix Dev com o objetivo de ampliar
sua presença digital e modernizar seus processos de gestão.

O Projeto Integrador foi dividido entre os integrantes da equipe,
sendo cada membro responsável por uma parte do desenvolvimento
das soluções solicitadas pela empresa.

Este repositório apresenta o sistema de gestão desenvolvido para
facilitar o gerenciamento de produtos, clientes, pedidos, estoque
e vendas, centralizando essas informações em uma única aplicação.

O sistema apresenta uma interface intuitiva, organizada e minimalista,
respeitando a identidade visual da empresa e utilizando os componentes
nativos do Streamlit, sem a utilização de HTML ou CSS.

## Tecnologias utilizadas

- Python
- Streamlit
- SQLite
- Git
- GitHub
- Visual Studio Code

## Funcionalidades

### Login

- Interface de acesso ao sistema.
- Campos de e-mail, CPF e senha.
- Acesso demonstrativo para apresentação do projeto.

### Dashboard

- Total de produtos cadastrados.
- Total de clientes cadastrados.
- Total de pedidos realizados.
- Valor total das vendas.
- Gráfico de vendas mensais.
- Atualização dos indicadores conforme os dados do sistema.

### Produtos

- Visualização dos produtos cadastrados.
- Pesquisa por nome ou categoria.
- Cadastro de novos produtos.
- Edição de informações.
- Exclusão de produtos sem pedidos vinculados.
- Controle de preços e estoque.

### Clientes

- Visualização dos clientes cadastrados.
- Consulta de nome, e-mail e telefone.
- Pesquisa por nome, e-mail ou telefone.
- Dados demonstrativos previamente cadastrados.

### Pedidos

- Registro de novos pedidos.
- Seleção de clientes e produtos.
- Cálculo automático do valor total.
- Controle da quantidade disponível em estoque.
- Histórico e pesquisa de pedidos.
- Atualização do status dos pedidos.
- Redução automática do estoque ao registrar um pedido.
- Devolução dos produtos ao estoque em caso de cancelamento.

## Validações e regras de negócio

O sistema possui validações para preservar a integridade dos dados
e garantir o funcionamento adequado das operações:

- Não permite preços negativos ou iguais a zero.
- Não permite estoque negativo.
- Não permite cadastrar produtos sem nome.
- Não permite pedidos com quantidade inferior a uma unidade.
- Não permite pedidos acima do estoque disponível.
- Não permite excluir produtos vinculados a pedidos.
- Pedidos cancelados não são contabilizados nas vendas.
- Pedidos entregues ou cancelados não podem ter seu status alterado.

## Banco de dados

O sistema utiliza SQLite para armazenar e gerenciar as informações
necessárias para as operações da empresa.

O banco de dados é composto por quatro tabelas:

- clientes
- produtos
- pedidos
- itens_pedido

As tabelas possuem relacionamentos que permitem integrar os dados
dos clientes, produtos e pedidos, garantindo a organização e a
integridade das informações.

## Estrutura do projeto

```text
vest/
├── .streamlit/
│   └── config.toml
├── app.py
├── banco.py
├── login.py
├── home.py
├── produtos.py
├── cadastro.py
├── clientes.py
├── pedidos.py
└── vest.db
```

### Organização dos arquivos

- app.py: arquivo principal e navegação entre as telas.
- banco.py: conexão, criação e configuração do banco de dados.
- login.py: interface de acesso ao sistema.
- home.py: dashboard e indicadores de vendas.
- produtos.py: visualização, pesquisa e exclusão de produtos.
- cadastro.py: cadastro e edição de produtos.
- clientes.py: visualização e pesquisa de clientes.
- pedidos.py: registro e gerenciamento de pedidos.
- config.toml: configuração da identidade visual do sistema.
- vest.db: banco de dados SQLite.


## Aprendizados

Durante o desenvolvimento deste sistema, foram aplicados conhecimentos
adquiridos no curso técnico de Desenvolvimento de Sistemas, incluindo:

- Lógica de programação.
- Desenvolvimento de interfaces.
- Organização e modularização de código.
- Banco de dados relacionais.
- Operações CRUD.
- Validação de dados.
- Levantamento de requisitos.
- Regras de negócio.
- Versionamento de código com Git e GitHub.
- Desenvolvimento de soluções para necessidades empresariais.
- Trabalho em equipe e divisão de responsabilidades.

## Status do projeto

Desenvolvimento das funcionalidades principais concluído.

Sistema em fase de testes, revisão e aprimoramentos para a
apresentação final do Projeto Integrador.

## Desenvolvedor

**André Luis Vaz Bispo**

Estudante de Desenvolvimento de Sistemas — SENAI Jandira.

Integrante da equipe Phoenix Dev.

Responsável pelo desenvolvimento do sistema de gestão da V’ÉST,
incluindo a interface, o banco de dados, as funcionalidades
e a implementação das regras de negócio.

GitHub: [Bispokkjsz](https://github.com/Bispokkjsz)

GitHub do projeto: [Projeto VÉST](https://github.com/gabrielmpc-lab/projeto-integrado)

## Informações do projeto

- Empresa contratante: V’ÉST
- Equipe de desenvolvimento: Phoenix Dev
- Instituição: SENAI Jandira
- Curso: Desenvolvimento de Sistemas
- Ano: 2026

---

Sistema desenvolvido pela Phoenix Dev para a V’ÉST.

Projeto Integrador — SENAI Jandira, 2026.

Projeto acadêmico baseado em um cenário empresarial simulado.
