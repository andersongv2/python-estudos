import secrets
import string

caracteres = string.ascii_letters + string.digits + string.punctuation

tamanho = int(input("Quantos caracteres você quer na senha?"))

senha =     ''.join(secrets.choice(caracteres) for _ in range(tamanho))

print("Sua senha segura:", senha)
