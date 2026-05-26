"""
utils/validators.py
Funções de validação reutilizáveis em toda a aplicação.
"""

import re


def is_valid_email(email: str) -> bool:
    """Valida se a string é um e-mail no formato correto."""
    pattern = r"^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email.strip()))


def is_valid_name(name: str) -> bool:
    """Valida se o nome tem pelo menos 2 caracteres não brancos."""
    return len(name.strip()) >= 2


def sanitize(value: str) -> str:
    """Remove espaços extras das extremidades de uma string."""
    return value.strip()
