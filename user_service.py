"""
services/user_service.py
Camada de serviço — contém as regras de negócio.
Orquestra o repositório e aplica validações antes de persistir dados.
"""

from typing import List, Optional

from models.user import User
from repositories.user_repository import UserRepository
from utils.validators import is_valid_email, is_valid_name, sanitize


class UserServiceError(Exception):
    """Exceção base para erros de negócio no serviço de usuários."""


class UserService:
    """
    Orquestra as operações de usuário com validações e regras de negócio.
    """

    def __init__(self) -> None:
        self._repo = UserRepository()

    # ------------------------------------------------------------------ #
    #  CREATE                                                              #
    # ------------------------------------------------------------------ #
    def create_user(self, name: str, email: str) -> User:
        """
        Cria um novo usuário após validar os dados.

        Raises:
            UserServiceError: se os dados forem inválidos ou e-mail já existir.
        """
        name = sanitize(name)
        email = sanitize(email).lower()

        if not is_valid_name(name):
            raise UserServiceError("Nome deve ter pelo menos 2 caracteres.")
        if not is_valid_email(email):
            raise UserServiceError(f"E-mail inválido: '{email}'.")
        if self._repo.get_by_email(email):
            raise UserServiceError(f"E-mail '{email}' já está cadastrado.")

        return self._repo.create(name, email)

    # ------------------------------------------------------------------ #
    #  READ                                                                #
    # ------------------------------------------------------------------ #
    def get_user(self, user_id: int) -> User:
        """
        Retorna um usuário pelo ID.

        Raises:
            UserServiceError: se o usuário não for encontrado.
        """
        user = self._repo.get_by_id(user_id)
        if not user:
            raise UserServiceError(f"Usuário com ID {user_id} não encontrado.")
        return user

    def list_users(self) -> List[User]:
        """Retorna todos os usuários cadastrados."""
        return self._repo.get_all()

    def search_users(self, term: str) -> List[User]:
        """Busca usuários pelo nome (busca parcial)."""
        term = sanitize(term)
        if not term:
            raise UserServiceError("Informe um termo para a busca.")
        return self._repo.search_by_name(term)

    # ------------------------------------------------------------------ #
    #  UPDATE                                                              #
    # ------------------------------------------------------------------ #
    def update_user(self, user_id: int, name: str, email: str) -> User:
        """
        Atualiza um usuário existente após validar os dados.

        Raises:
            UserServiceError: se os dados forem inválidos, o usuário não existir,
                              ou o e-mail já pertencer a outro usuário.
        """
        name = sanitize(name)
        email = sanitize(email).lower()

        if not is_valid_name(name):
            raise UserServiceError("Nome deve ter pelo menos 2 caracteres.")
        if not is_valid_email(email):
            raise UserServiceError(f"E-mail inválido: '{email}'.")

        # Garante que o e-mail não pertence a outro usuário
        existing = self._repo.get_by_email(email)
        if existing and existing.id != user_id:
            raise UserServiceError(f"E-mail '{email}' já está em uso por outro usuário.")

        user = self._repo.update(user_id, name, email)
        if not user:
            raise UserServiceError(f"Usuário com ID {user_id} não encontrado.")
        return user

    # ------------------------------------------------------------------ #
    #  DELETE                                                              #
    # ------------------------------------------------------------------ #
    def delete_user(self, user_id: int) -> None:
        """
        Remove um usuário pelo ID.

        Raises:
            UserServiceError: se o usuário não for encontrado.
        """
        if not self._repo.delete(user_id):
            raise UserServiceError(f"Usuário com ID {user_id} não encontrado.")
