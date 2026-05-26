"""
main.py
Ponto de entrada da aplicação — menu interativo no terminal.
"""

import sys

from database.connection import init_db
from services.user_service import UserService, UserServiceError


# ────────────────────────────────────────────────────────────────────────
#  Helpers de exibição
# ────────────────────────────────────────────────────────────────────────

LINE = "─" * 55


def header(title: str) -> None:
    print(f"\n{LINE}")
    print(f"  {title}")
    print(LINE)


def print_user(user) -> None:
    print(f"  ID        : {user.id}")
    print(f"  Nome      : {user.name}")
    print(f"  E-mail    : {user.email}")
    print(f"  Criado em : {user.created_at}")
    print(f"  Atualizado: {user.updated_at}")


def pause() -> None:
    input("\n  [ Pressione ENTER para continuar ] ")


# ────────────────────────────────────────────────────────────────────────
#  Ações do menu
# ────────────────────────────────────────────────────────────────────────

def create_user(service: UserService) -> None:
    header("➕  CRIAR USUÁRIO")
    name = input("  Nome   : ").strip()
    email = input("  E-mail : ").strip()
    try:
        user = service.create_user(name, email)
        print(f"\n  ✅ Usuário criado com sucesso!")
        print_user(user)
    except UserServiceError as e:
        print(f"\n  ❌ Erro: {e}")
    pause()


def list_users(service: UserService) -> None:
    header("📋  LISTAR USUÁRIOS")
    users = service.list_users()
    if not users:
        print("  Nenhum usuário cadastrado.")
    for i, user in enumerate(users):
        print(f"\n  [{i + 1}]")
        print_user(user)
    pause()


def get_user(service: UserService) -> None:
    header("🔍  BUSCAR USUÁRIO POR ID")
    try:
        user_id = int(input("  ID : ").strip())
        user = service.get_user(user_id)
        print()
        print_user(user)
    except ValueError:
        print("\n  ❌ ID inválido.")
    except UserServiceError as e:
        print(f"\n  ❌ Erro: {e}")
    pause()


def search_users(service: UserService) -> None:
    header("🔎  BUSCAR USUÁRIOS POR NOME")
    term = input("  Termo : ").strip()
    try:
        users = service.search_users(term)
        if not users:
            print("  Nenhum usuário encontrado.")
        for i, user in enumerate(users):
            print(f"\n  [{i + 1}]")
            print_user(user)
    except UserServiceError as e:
        print(f"\n  ❌ Erro: {e}")
    pause()


def update_user(service: UserService) -> None:
    header("✏️   ATUALIZAR USUÁRIO")
    try:
        user_id = int(input("  ID     : ").strip())
        # Mostra dados atuais
        current = service.get_user(user_id)
        print(f"  Nome atual   : {current.name}")
        print(f"  E-mail atual : {current.email}")

        name = input("  Novo nome    : ").strip()
        email = input("  Novo e-mail  : ").strip()

        user = service.update_user(user_id, name, email)
        print(f"\n  ✅ Usuário atualizado com sucesso!")
        print_user(user)
    except ValueError:
        print("\n  ❌ ID inválido.")
    except UserServiceError as e:
        print(f"\n  ❌ Erro: {e}")
    pause()


def delete_user(service: UserService) -> None:
    header("🗑️   REMOVER USUÁRIO")
    try:
        user_id = int(input("  ID : ").strip())
        confirm = input(f"  Confirma remoção do ID {user_id}? (s/N) : ").strip().lower()
        if confirm != "s":
            print("  Operação cancelada.")
        else:
            service.delete_user(user_id)
            print(f"\n  ✅ Usuário {user_id} removido com sucesso.")
    except ValueError:
        print("\n  ❌ ID inválido.")
    except UserServiceError as e:
        print(f"\n  ❌ Erro: {e}")
    pause()


# ────────────────────────────────────────────────────────────────────────
#  Menu principal
# ────────────────────────────────────────────────────────────────────────

MENU = """
  1 · Criar usuário
  2 · Listar todos
  3 · Buscar por ID
  4 · Buscar por nome
  5 · Atualizar usuário
  6 · Remover usuário
  0 · Sair
"""

ACTIONS = {
    "1": create_user,
    "2": list_users,
    "3": get_user,
    "4": search_users,
    "5": update_user,
    "6": delete_user,
}


def main() -> None:
    init_db()           # garante que as tabelas existam
    service = UserService()

    print("\n  ╔══════════════════════════════════════════╗")
    print("  ║       CRUD Python + SQL  🐍              ║")
    print("  ╚══════════════════════════════════════════╝")

    while True:
        print(f"\n{LINE}")
        print("  MENU PRINCIPAL")
        print(LINE)
        print(MENU)
        choice = input("  Escolha : ").strip()

        if choice == "0":
            print("\n  Até logo! 👋\n")
            sys.exit(0)

        action = ACTIONS.get(choice)
        if action:
            action(service)
        else:
            print("  ⚠️  Opção inválida.")


if __name__ == "__main__":
    main()
