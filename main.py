import unicodedata
import re
nomes_acentuados = ["João", "María", "François", "Müller"]
def normalizar_nome(nome):
    nome_normalizado = unicodedata.normalize('NFD', nome)
    nome_sem_acentos = re.sub(r'[\u0300-\u036f]', '', nome_normalizado)
    return nome_sem_acentos.lower()
print("Nomes originais que contêm a letra 'a' (após normalização):")
print("-" * 50)
for nome in nomes_acentuados:
    nome_normalizado = normalizar_nome(nome)
    if 'a' in nome_normalizado:
        print(nome)
print("-" * 50)