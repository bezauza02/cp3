temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]
]

maior_risco = 0
sala_maior_risco = ""


for i, sala in enumerate(temperaturas):
    media = sum(sala) / len(sala)

    registros_criticos = 0
    for temp in sala:
        if temp >= 33:
            registros_criticos += 1


    print(f"Sala {i + 1}")
    print(f"Média: {media}")
    print(f"Registros críticos: {registros_criticos}\n")


    if registros_criticos > maior_risco:
        maior_risco = registros_criticos
        sala_maior_risco = f"Sala {i + 1}"


print(f"Sala com maior risco: {sala_maior_risco}")