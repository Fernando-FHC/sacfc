from abc import ABC, abstractmethod
from datetime import datetime
import sqlite3
from modelos import Categoria, Tecnico, Solicitante, Chamado, Usuario
from seguranca import gerar_hash_senha, verificar_senha
class RepositorioBase(ABC):
    def __init__(self, conexao: sqlite3.Connection):
        self.conexao = conexao
    @abstractmethod
    def criar(self, *args, **kwargs):
        ...
    @abstractmethod
    def listar(self):
        ...
    @abstractmethod
    def buscar_por_id(self, id_registro: int):
        ...
    @abstractmethod
    def atualizar(self, id_registro: int, *args, **kwargs):
        ...
    @abstractmethod
    def excluir(self, id_registro: int):
        ...
class CategoriaRepositorio(RepositorioBase):
    def criar(self, nome, descricao):
        cursor = self.conexao.cursor()
        cursor.execute(
            "INSERT INTO categorias (nome, descricao) VALUES (?, ?)",
            (nome, descricao),
        )
        self.conexao.commit()
        return cursor.lastrowid
    def listar(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM categorias ORDER BY id_categoria")
        return [
            Categoria(linha["id_categoria"], linha["nome"], linha["descricao"])
            for linha in cursor.fetchall()
        ]
    def buscar_por_id(self, id_categoria):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM categorias WHERE id_categoria = ?", (id_categoria,))
        linha = cursor.fetchone()
        if linha is None:
            return None
        return Categoria(linha["id_categoria"], linha["nome"], linha["descricao"])
    def atualizar(self, id_categoria, nome, descricao):
        cursor = self.conexao.cursor()
        cursor.execute(
            "UPDATE categorias SET nome = ?, descricao = ? WHERE id_categoria = ?",
            (nome, descricao, id_categoria),
        )
        self.conexao.commit()
        return cursor.rowcount > 0
    def excluir(self, id_categoria):
        cursor = self.conexao.cursor()
        cursor.execute("DELETE FROM categorias WHERE id_categoria = ?", (id_categoria,))
        self.conexao.commit()
        return cursor.rowcount > 0
class TecnicoRepositorio(RepositorioBase):
    def criar(self, nome, especialidade, telefone, email):
        cursor = self.conexao.cursor()
        cursor.execute(
            "INSERT INTO tecnicos (nome, especialidade, telefone, email) VALUES (?, ?, ?, ?)",
            (nome, especialidade, telefone, email),
        )
        self.conexao.commit()
        return cursor.lastrowid
    def listar(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM tecnicos ORDER BY id_tecnico")
        return [
            Tecnico(linha["id_tecnico"], linha["nome"], linha["especialidade"],
                    linha["telefone"], linha["email"])
            for linha in cursor.fetchall()
        ]
    def buscar_por_id(self, id_tecnico):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM tecnicos WHERE id_tecnico = ?", (id_tecnico,))
        linha = cursor.fetchone()
        if linha is None:
            return None
        return Tecnico(linha["id_tecnico"], linha["nome"], linha["especialidade"],
                        linha["telefone"], linha["email"])
    def atualizar(self, id_tecnico, nome, especialidade, telefone, email):
        cursor = self.conexao.cursor()
        cursor.execute(
            "UPDATE tecnicos SET nome=?, especialidade=?, telefone=?, email=? WHERE id_tecnico=?",
            (nome, especialidade, telefone, email, id_tecnico),
        )
        self.conexao.commit()
        return cursor.rowcount > 0
    def excluir(self, id_tecnico):
        cursor = self.conexao.cursor()
        cursor.execute("DELETE FROM tecnicos WHERE id_tecnico = ?", (id_tecnico,))
        self.conexao.commit()
        return cursor.rowcount > 0
class SolicitanteRepositorio(RepositorioBase):
    def criar(self, nome, setor, telefone, email):
        cursor = self.conexao.cursor()
        cursor.execute(
            "INSERT INTO solicitantes (nome, setor, telefone, email) VALUES (?, ?, ?, ?)",
            (nome, setor, telefone, email),
        )
        self.conexao.commit()
        return cursor.lastrowid
    def listar(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM solicitantes ORDER BY id_solicitante")
        return [
            Solicitante(linha["id_solicitante"], linha["nome"], linha["setor"],
                        linha["telefone"], linha["email"])
            for linha in cursor.fetchall()
        ]
    def buscar_por_id(self, id_solicitante):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM solicitantes WHERE id_solicitante = ?", (id_solicitante,))
        linha = cursor.fetchone()
        if linha is None:
            return None
        return Solicitante(linha["id_solicitante"], linha["nome"], linha["setor"],
                            linha["telefone"], linha["email"])
    def atualizar(self, id_solicitante, nome, setor, telefone, email):
        cursor = self.conexao.cursor()
        cursor.execute(
            "UPDATE solicitantes SET nome=?, setor=?, telefone=?, email=? WHERE id_solicitante=?",
            (nome, setor, telefone, email, id_solicitante),
        )
        self.conexao.commit()
        return cursor.rowcount > 0
    def excluir(self, id_solicitante):
        cursor = self.conexao.cursor()
        cursor.execute("DELETE FROM solicitantes WHERE id_solicitante = ?", (id_solicitante,))
        self.conexao.commit()
        return cursor.rowcount > 0
class ChamadoRepositorio(RepositorioBase):
    CONSULTA_BASE = """
        SELECT c.*, cat.nome AS nome_categoria,
               s.nome AS nome_solicitante, t.nome AS nome_tecnico
        FROM chamados c
        JOIN categorias cat ON c.id_categoria = cat.id_categoria
        JOIN solicitantes s ON c.id_solicitante = s.id_solicitante
        LEFT JOIN tecnicos t ON c.id_tecnico = t.id_tecnico
    """
    def criar(self, titulo, descricao, prioridade, id_categoria, id_solicitante, id_tecnico=None):
        data_abertura = datetime.now().strftime("%d/%m/%Y %H:%M")
        cursor = self.conexao.cursor()
        cursor.execute(
            """INSERT INTO chamados
               (titulo, descricao, prioridade, status, data_abertura,
                id_categoria, id_solicitante, id_tecnico)
               VALUES (?, ?, ?, 'Aberto', ?, ?, ?, ?)""",
            (titulo, descricao, prioridade, data_abertura, id_categoria, id_solicitante, id_tecnico),
        )
        self.conexao.commit()
        return cursor.lastrowid
    def _montar_chamado(self, linha):
        return Chamado(
            linha["id_chamado"], linha["titulo"], linha["descricao"],
            linha["prioridade"], linha["status"], linha["data_abertura"],
            linha["data_fechamento"], linha["id_categoria"],
            linha["id_solicitante"], linha["id_tecnico"],
            nome_categoria=linha["nome_categoria"],
            nome_solicitante=linha["nome_solicitante"],
            nome_tecnico=linha["nome_tecnico"],
        )
    def listar(self):
        cursor = self.conexao.cursor()
        cursor.execute(self.CONSULTA_BASE + " ORDER BY c.id_chamado")
        return [self._montar_chamado(linha) for linha in cursor.fetchall()]
    def listar_por_status(self, status):
        cursor = self.conexao.cursor()
        cursor.execute(self.CONSULTA_BASE + " WHERE c.status = ? ORDER BY c.id_chamado", (status,))
        return [self._montar_chamado(linha) for linha in cursor.fetchall()]
    def buscar_por_id(self, id_chamado):
        cursor = self.conexao.cursor()
        cursor.execute(self.CONSULTA_BASE + " WHERE c.id_chamado = ?", (id_chamado,))
        linha = cursor.fetchone()
        return self._montar_chamado(linha) if linha else None
    def atualizar(self, id_chamado, titulo, descricao, prioridade, id_tecnico):
        cursor = self.conexao.cursor()
        cursor.execute(
            """UPDATE chamados
               SET titulo = ?, descricao = ?, prioridade = ?, id_tecnico = ?
               WHERE id_chamado = ?""",
            (titulo, descricao, prioridade, id_tecnico, id_chamado),
        )
        self.conexao.commit()
        return cursor.rowcount > 0
    def fechar_chamado(self, id_chamado):
        data_fechamento = datetime.now().strftime("%d/%m/%Y %H:%M")
        cursor = self.conexao.cursor()
        cursor.execute(
            "UPDATE chamados SET status = 'Fechado', data_fechamento = ? WHERE id_chamado = ?",
            (data_fechamento, id_chamado),
        )
        self.conexao.commit()
        return cursor.rowcount > 0
    def excluir(self, id_chamado):
        cursor = self.conexao.cursor()
        cursor.execute("DELETE FROM chamados WHERE id_chamado = ?", (id_chamado,))
        self.conexao.commit()
        return cursor.rowcount > 0
class UsuarioRepositorio(RepositorioBase):
    def criar(self, nome_usuario, senha, tipo_usuario, nome_completo):
        senha_hash, salt = gerar_hash_senha(senha)
        cursor = self.conexao.cursor()
        cursor.execute(
            """INSERT INTO usuarios (nome_usuario, senha_hash, salt, tipo_usuario, nome_completo)
               VALUES (?, ?, ?, ?, ?)""",
            (nome_usuario, senha_hash, salt, tipo_usuario, nome_completo),
        )
        self.conexao.commit()
        return cursor.lastrowid
    def _montar(self, linha):
        return Usuario(
            linha["id_usuario"], linha["nome_usuario"], linha["senha_hash"],
            linha["salt"], linha["tipo_usuario"], linha["nome_completo"],
        )
    def listar(self):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM usuarios ORDER BY id_usuario")
        return [self._montar(linha) for linha in cursor.fetchall()]
    def buscar_por_id(self, id_usuario):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        linha = cursor.fetchone()
        return self._montar(linha) if linha else None
    def buscar_por_nome_usuario(self, nome_usuario):
        cursor = self.conexao.cursor()
        cursor.execute("SELECT * FROM usuarios WHERE nome_usuario = ?", (nome_usuario,))
        linha = cursor.fetchone()
        return self._montar(linha) if linha else None
    def atualizar(self, id_usuario, tipo_usuario, nome_completo, nova_senha=None):
        cursor = self.conexao.cursor()
        if nova_senha:
            senha_hash, salt = gerar_hash_senha(nova_senha)
            cursor.execute(
                """UPDATE usuarios SET tipo_usuario = ?, nome_completo = ?,
                   senha_hash = ?, salt = ? WHERE id_usuario = ?""",
                (tipo_usuario, nome_completo, senha_hash, salt, id_usuario),
            )
        else:
            cursor.execute(
                "UPDATE usuarios SET tipo_usuario = ?, nome_completo = ? WHERE id_usuario = ?",
                (tipo_usuario, nome_completo, id_usuario),
            )
        self.conexao.commit()
        return cursor.rowcount > 0
    def excluir(self, id_usuario):
        cursor = self.conexao.cursor()
        cursor.execute("DELETE FROM usuarios WHERE id_usuario = ?", (id_usuario,))
        self.conexao.commit()
        return cursor.rowcount > 0
    def autenticar(self, nome_usuario, senha):
        usuario = self.buscar_por_nome_usuario(nome_usuario)
        if usuario is None:
            return None
        if verificar_senha(senha, usuario.senha_hash, usuario.salt):
            return usuario
        return None