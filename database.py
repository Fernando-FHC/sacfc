import sqlite3
from seguranca import gerar_hash_senha
class Conexao:
    def __init__(self, caminho_bd: str = "chamados.db"):
        self.caminho_bd = caminho_bd
        self.conexao = None
    def conectar(self) -> sqlite3.Connection:
        self.conexao = sqlite3.connect(self.caminho_bd)
        # Sem essa linha, o SQLite ignora as restrições de FOREIGN KEY.
        self.conexao.execute("PRAGMA foreign_keys = ON")
        # row_factory permite acessar as colunas pelo nome (linha["nome"]).
        self.conexao.row_factory = sqlite3.Row
        return self.conexao
    def desconectar(self) -> None:
        if self.conexao is not None:
            self.conexao.close()
    def criar_tabelas(self) -> None:
        comandos = """
        CREATE TABLE IF NOT EXISTS categorias (
            id_categoria INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL UNIQUE,
            descricao TEXT
        );

        CREATE TABLE IF NOT EXISTS tecnicos (
            id_tecnico INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            especialidade TEXT,
            telefone TEXT,
            email TEXT
        );

        CREATE TABLE IF NOT EXISTS solicitantes (
            id_solicitante INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            setor TEXT,
            telefone TEXT,
            email TEXT
        );

        CREATE TABLE IF NOT EXISTS chamados (
            id_chamado INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT,
            prioridade TEXT NOT NULL DEFAULT 'Média'
                CHECK (prioridade IN ('Baixa', 'Média', 'Alta')),
            status TEXT NOT NULL DEFAULT 'Aberto'
                CHECK (status IN ('Aberto', 'Em Andamento', 'Fechado')),
            data_abertura TEXT NOT NULL,
            data_fechamento TEXT,
            id_categoria INTEGER NOT NULL,
            id_solicitante INTEGER NOT NULL,
            id_tecnico INTEGER,
            FOREIGN KEY (id_categoria) REFERENCES categorias (id_categoria),
            FOREIGN KEY (id_solicitante) REFERENCES solicitantes (id_solicitante),
            FOREIGN KEY (id_tecnico) REFERENCES tecnicos (id_tecnico)
        );

        CREATE TABLE IF NOT EXISTS usuarios (
            id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_usuario TEXT NOT NULL UNIQUE,
            senha_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            tipo_usuario TEXT NOT NULL DEFAULT 'Usuário'
                CHECK (tipo_usuario IN ('Administrador', 'Usuário')),
            nome_completo TEXT
        );
        """
        self.conexao.executescript(comandos)
        self.conexao.commit()
