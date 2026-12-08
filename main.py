from src.decryption import decrypt_text
from src.encryption import encrypt_text
from src.menu import show_menu


def read_key():
    while True:
        try:
            key = int(input("Digite a chave (1 a 25): "))
        except ValueError:
            print("A chave precisa ser um número inteiro.")
            continue

        if 1 <= key <= 25:
            return key
        print("A chave precisa estar entre 1 e 25.")


def main():
    while True:
        show_menu()

        match input(">> ").strip():
            case "1":
                message = input("Digite a mensagem: ")
                print(encrypt_text(message, read_key()))
            case "2":
                message = input("Digite a mensagem criptografada: ")
                print(decrypt_text(message, read_key()))
            case "3":
                print("Saindo...")
                break
            case _:
                print("Opção inválida.")

        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()