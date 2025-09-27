# Lista de equipes (exemplo)
equipes = [
    ("Tigres", [10, 8, 7, 9]),
    ("Leões", [6, 5, 7, 8]),
    ("Águias", [9, 9, 10, 8]),
    ("Lobos", [7, 6, 5, 6])
]

# --- 1) Calcular a média das pontuações ---
medias = []
for equipe, pontos in equipes:
    media = sum(pontos) / len(pontos)
    medias.append(media)

print("Médias calculadas:", medias)

# --- 2) Criar lista de classificação com (nome, média) ---
classificacao = [(equipes[i][0], medias[i]) for i in range(len(equipes))]

# --- 3) Ordenar por média (decrescente) ---
classificacao.sort(key=lambda x: x[1], reverse=True)

# --- 4) Exibir classificação final ---
print("\n=== CLASSIFICAÇÃO FINAL ===")
for pos, (nome, media) in enumerate(classificacao, start=1):
    print(f"{pos}º lugar: {nome} — média {media:.2f}")



    
