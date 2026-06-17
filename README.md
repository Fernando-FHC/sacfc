# Sistema de Abertura, Controle e Fechamento de Chamados

Aplicação de terminal para gerenciar chamados de Informática,
Telefonia e Manutenção Geral, com login de acesso, persistência em
banco de dados SQLite3 e implementação orientada a objetos.

## Requisitos

- Python 3.8 ou superior
- Nenhuma dependência externa (usa apenas `sqlite3`, `abc`, `hashlib`,
  `random` e `datetime`, todos da biblioteca padrão do Python)

## Como executar

No terminal, dentro da pasta do projeto:

```
python main.py
```

ou, dependendo da instalação:

```
python3 main.py
```

Na primeira execução, o sistema cria automaticamente o arquivo
`chamados.db` (banco SQLite3) na mesma pasta, com as tabelas já
estruturadas e alguns dados de exemplo, para facilitar a demonstração.

## Observação sobre acentuação no Windows

Em alguns terminais antigos do Windows (cmd.exe com a página de
código padrão), caracteres acentuados podem aparecer incorretamente.
Caso isso ocorra, rode antes o comando:

```
chcp 65001
```

Ou utilize o terminal integrado do VS Code / Windows Terminal, que já
funcionam em UTF-8 por padrão.

## Login e perfis de acesso

Ao abrir o sistema, é necessário informar usuário e senha. Duas
contas já vêm cadastradas por padrão:

| Usuário   | Senha         | Perfil          |
|-----------|---------------|-----------------|
| `admin`   | `admin123`    | Administrador   |
| `usuario` | `usuario123`  | Usuário         |

**Administradores** têm controle total: gerenciam categorias,
técnicos, solicitantes, chamados (abrir, atualizar, fechar, excluir)
e também as próprias contas de acesso (menu "Gerenciar Usuários").

**Usuários** só têm acesso a duas opções no menu: abrir um novo
chamado e listar os chamados existentes. Não conseguem atualizar,
fechar ou excluir chamados, nem atribuir um técnico ao abrir um
chamado (essa atribuição é feita depois por um Administrador), e não
têm acesso aos menus de Categorias, Técnicos, Solicitantes e
Usuários.

As senhas nunca são salvas em texto puro: são armazenadas como hash
(SHA-256) com um salt aleatório por usuário, usando apenas os módulos
`hashlib` e `random` da biblioteca padrão do Python.

> Por se tratar de um protótipo acadêmico, recomenda-se trocar a
> senha da conta `admin` (no menu "Gerenciar Usuários") antes de usar
> o sistema em qualquer cenário real.

> Se você já tinha um `chamados.db` de uma versão anterior deste
> projeto, é recomendável apagá-lo antes de rodar esta versão: o
> formato do hash de senha mudou, então contas criadas antes não
> conseguiriam mais fazer login. Apagando o arquivo, ele é recriado
> do zero com as contas padrão já no novo formato.

## Estrutura dos arquivos

- `main.py` — ponto de entrada do sistema.
- `database.py` — conexão com o banco SQLite3 e criação das tabelas.
- `seguranca.py` — geração e verificação de hash de senhas.
- `modelos.py` — classes que representam as entidades (Categoria,
  Técnico, Solicitante, Chamado, Usuário).
- `repositorios.py` — classe abstrata `RepositorioBase` e os
  repositórios concretos responsáveis pelo CRUD de cada tabela,
  incluindo a autenticação de login.
- `menu.py` — interface de terminal: login, validação de entrada e os
  menus de Categorias, Técnicos, Solicitantes, Chamados e Usuários.

## Funcionalidades

- Login com usuário e senha (hash + salt) antes de liberar o acesso
  ao sistema.
- Controle de acesso por perfil: Administrador (controle geral) e
  Usuário (somente abertura e listagem de chamados).
- Menu principal com acesso, para Administradores, à gestão de
  Categorias, Técnicos, Solicitantes, Chamados e Usuários.
- CRUD completo (cadastrar, listar, buscar por ID, atualizar, excluir)
  em todas as tabelas.
- Fluxo específico de abertura e fechamento de chamados, com data de
  abertura e fechamento registradas automaticamente.
- Listagem de chamados filtrada por status.
- Opção de encerrar sessão (voltar à tela de login) sem precisar
  fechar e abrir o programa novamente.
- Validação de todas as entradas do usuário e tratamento de erros
  (incluindo violações de chave estrangeira e de login duplicado),
  para que o sistema nunca seja interrompido de forma abrupta.
