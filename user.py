"""
models/user.py
Define o modelo de dados do usuário usando dataclass.
"""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class User:
    """Representa um usuário na aplicação."""

    id: Optional[int]
    name: str
    email: str
    created_at: Optional[str] = field(default=None)
    updated_at: Optional[str] = field(default=None)

    def __str__(self) -> str:
        return (
            f"User("
            f"id={self.id}, "
            f"name='{self.name}', "
            f"email='{self.email}', "
            f"created_at='{self.created_at}', "
            f"updated_at='{self.updated_at}'"
            f")"
        )

    def to_dict(self) -> dict:
        """Converte o usuário para dicionário."""
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
