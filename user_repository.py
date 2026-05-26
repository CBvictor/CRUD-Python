"""
repositories/user_repository.py
Camada de acesso a dados — todo SQL fica aqui.
Implementa o Repository Pattern para isolar o banco de dados.
"""

from typing import List, Optional

from database.connection import get_connection
from models.user import User


class UserRepository:
    """Executa as operações SQL da tabela users."""

    # ------------------------------------------------------------------ #
    #  CREATE                                                              #
    # ------------------------------------------------------------------ #
    def create(self, name: str, email: str) -> User:
        """Insere um novo usuário e retorna o objeto criado."""
        sql = """
        INSERT INTO users (name, email)
        VALUES (?, ?)
        """
        with get_connection() as conn:
            cursor = conn.execute(sql, (name, email))
            conn.commit()
            user_id = cursor.lastrowid
        return self.get_by_id(user_id)

    # ------------------------------------------------------------------ #
    #  READ                                                                #
    # ------------------------------------------------------------------ #
    def get_by_id(self, user_id: int) -> Optional[User]:
        """Retorna um usuário pelo ID, ou None se não encontrado."""
        sql = "SELECT * FROM users WHERE id = ?"
        with get_connection() as conn:
            row = conn.execute(sql, (user_id,)).fetchone()
        return self._row_to_user(row) if row else None

    def get_by_email(self, email: str) -> Optional[User]:
        """Retorna um usuário pelo e-mail, ou None se não encontrado."""
        sql = "SELECT * FROM users WHERE email = ?"
        with get_connection() as conn:
            row = conn.execute(sql, (email,)).fetchone()
        return self._row_to_user(row) if row else None

    def get_all(self) -> List[User]:
        """Retorna todos os usuários ordenados por nome."""
        sql = "SELECT * FROM users ORDER BY name"
        with get_connection() as conn:
            rows = conn.execute(sql).fetchall()
        return [self._row_to_user(row) for row in rows]

    def search_by_name(self, term: str) -> List[User]:
        """Busca usuários cujo nome contenha o termo informado."""
        sql = "SELECT * FROM users WHERE name LIKE ? ORDER BY name"
        with get_connection() as conn:
            rows = conn.execute(sql, (f"%{term}%",)).fetchall()
        return [self._row_to_user(row) for row in rows]

    # ------------------------------------------------------------------ #
    #  UPDATE                                                              #
    # ------------------------------------------------------------------ #
    def update(self, user_id: int, name: str, email: str) -> Optional[User]:
        """Atualiza nome e e-mail de um usuário. Retorna o usuário atualizado."""
        sql = """
        UPDATE users
        SET name = ?,
            email = ?,
            updated_at = datetime('now', 'localtime')
        WHERE id = ?
        """
        with get_connection() as conn:
            cursor = conn.execute(sql, (name, email, user_id))
            conn.commit()
            if cursor.rowcount == 0:
                return None
        return self.get_by_id(user_id)

    # ------------------------------------------------------------------ #
    #  DELETE                                                              #
    # ------------------------------------------------------------------ #
    def delete(self, user_id: int) -> bool:
        """Remove um usuário pelo ID. Retorna True se removido."""
        sql = "DELETE FROM users WHERE id = ?"
        with get_connection() as conn:
            cursor = conn.execute(sql, (user_id,))
            conn.commit()
        return cursor.rowcount > 0

    # ------------------------------------------------------------------ #
    #  HELPER                                                              #
    # ------------------------------------------------------------------ #
    @staticmethod
    def _row_to_user(row: object) -> User:
        """Converte uma linha do banco em um objeto User."""
        return User(
            id=row["id"],
            name=row["name"],
            email=row["email"],
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )
