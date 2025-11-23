import itertools
import time

senha = "142082"

digitos = "0123456789"

print("Quebrando a senha...\n")

tempoI = time.perf_counter()

for tentativas in itertools.product(digitos, repeat=len(senha)):
    tentativaStr = "".join(tentativas)
    print("Tentando", tentativaStr)

    if senha == tentativaStr:
        tempof = time.perf_counter()
        tempoT = int(tempof-tempoI)
        if tempoT > 60:
            Tmin = int(tempoT/60)
            print("Senha desoberta: ", tentativaStr)
            print(f"Tempo: {Tmin} minutos ")
        else:
            print("Senha desoberta: ", tentativaStr)
            print(f"Tempo: {tempoT} segundos ")
        break