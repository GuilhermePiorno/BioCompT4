import sys

# Pontuação de Gap
g = -2 
p = 1

if len(sys.argv) < 4:
    exit("""Para comparação múltipla, insira pelo menos 3 cadeias.\n
         Formato: python main.py [FILE_1] [FILE_2]
         [FILE_1] - File name 1(path)\n
         [FILE_2] - File name 2(path)\n
         [FILE_3] - File name 3(path)\n
         Exemplo: python3 main.py seq1.txt seq2.txt seq3.txt""")

# Leitura argv => paths => sequencias
filepaths = []
for path in sys.argv[1:]:
    filepaths.append(path)

sequencias = []
for path in filepaths:
    try:
        with open(path, "r", encoding="utf-8") as my_file:
            # Use .strip() para remover espaços em branco e novas linhas
            sequencias.append(my_file.read().strip().replace("\n", "")) 
    except FileNotFoundError:
        print(f'Arquivo {path} não encontrado.')
        sys.exit(1)

def similaridade(cadeia1, cadeia2):
    col = len(cadeia1) + 1
    lin = len(cadeia2) + 1

    # Matriz de Pontuações
    matglobal = [[0 for _ in range(col)] for _ in range(lin)]

    for l in range(lin):
        for c in range(col):
            if l == 0 or c == 0:
                # Inicialização da primeira linha/coluna
                matglobal[l][c] = g * (l + c) 
            else:
                # Pontuação para Match/Mismatch (diagonal)
                match_mismatch_score = p if cadeia1[c-1] == cadeia2[l-1] else -p
                
                # Opções de movimento (global)
                score_diag = matglobal[l-1][c-1] + match_mismatch_score
                score_up = matglobal[l-1][c] + g
                score_left = matglobal[l][c-1] + g

                # Valor máximo
                matglobal[l][c] = max(score_up, score_diag, score_left)
    # print(matglobal)
    return matglobal[lin-1][col-1], matglobal


# ============ Alinha global (modificada)
# dna1 <- seq_estrela
# dna2 <- sequencias[i]
# retorna s <- sequencia, t <- estrelha alinhada
def alinha(i, j, mat, dna1, dna2, g, pos):
    if i == 0 and j == 0:
        return [], []
    
    # 1. Movimento CIMA (Gap em dna1 / dna na linha, seq2)
    if i > 0 and mat[i][j] == mat[i-1][j] + g:
        alinha_s, alinha_t = alinha(i-1, j, mat, dna1, dna2, g, pos)
        # Adiciona o caractere de dna2 e o gap ao FIM das listas
        # alinha_s.append(dna2[i-1])
        alinha_s.append([dna2[i-1], -1])
        alinha_t.append(["_", -1])
        return alinha_s, alinha_t
        
    # 2. Movimento DIAGONAL (Match/Mismatch)
    match_score = p if dna1[j-1] == dna2[i-1] else -p
    if i > 0 and j > 0 and mat[i][j] == mat[i-1][j-1] + match_score:
        alinha_s, alinha_t = alinha(i-1, j-1, mat, dna1, dna2, g, pos-1)
        # Adiciona os caracteres ao FIM das listas
        alinha_s.append([dna2[i-1], pos])
        alinha_t.append([dna1[j-1], pos])
        # print(f"{dna2[i-1]} gets {pos}")
        return alinha_s, alinha_t
        
    # 3. Movimento ESQUERDA (Gap em dna2 / dna na coluna, seq1)
    elif j > 0 and mat[i][j] == mat[i][j-1] + g:
        alinha_s, alinha_t = alinha(i, j-1, mat, dna1, dna2, g, pos-1)
        # Adiciona o gap e o caractere de dna1 ao FIM das listas
        alinha_s.append(["_", pos])
        alinha_t.append([dna1[j-1], pos])
        # print(f"_ gets {pos}")
        return alinha_s, alinha_t
        
    return [], []


# =========================
mat = [[0 for _ in range(len(sequencias))] for _ in range(len(sequencias))]
# Preenchimento da matriz de pontuação entre pares.
for i in range(0, len(sequencias)):
    for j in range(i+1, len(sequencias)):
        mat[i][j], _ = mat[j][i], _ = similaridade(sequencias[i], sequencias[j])

for i in range(0, len(sequencias)):
    mat[i][i] = 0

print("========= sequencias:")
for seq in sequencias:
    print(seq)

# Seleção da sequência "estrela".
estrela_idx = -1
max_score = 0
for j in range(len(sequencias)):
    max_score += mat[0][j]
    estrela_idx = 0
print("\n========= Soma das pontuações:")
print(f"Cadeia {0}, score: {max_score}")

for i in range(1, len(sequencias)):
    soma = 0
    for j in range(len(sequencias)):
        soma += mat[i][j]
        if soma > max_score:
            max_score = soma
            estrela_idx = i
    print(f"Cadeia {i}, score: {soma}")
    soma = 0

print("\n========= estrela:")
print(f"Sequência: {sequencias[estrela_idx]}")
print(f"Score: {max_score}")


# Gera os alinhamentos globais com a cadeia estrela
starXSequence = [[] for _ in range(len(sequencias))]
sequenceXStar = [[] for _ in range(len(sequencias))]
seq_estrela = sequencias[estrela_idx]
estrela_max_idx = len(seq_estrela)-1
for i in range(len(sequencias)):
    # if i != estrela_idx:
    _, matsim = similaridade(seq_estrela, sequencias[i])
    # print("-------------")
    # print(f"{sequencias[i]}")
    sequencia, estrela_alinhada = alinha(len(sequencias[i]), len(seq_estrela), matsim, seq_estrela, sequencias[i], g, estrela_max_idx)
    starXSequence[i] = estrela_alinhada
    sequenceXStar[i] = sequencia


# Gera listas de lista da posição dos gaps resultante do alinhamento star vs sequencia[i]
posicao_gaps = [[] for _ in range(len(sequencias))]
# para cada sequencia nao estrela
for i in range(len(starXSequence)):
    count = 0
    j = 0
    letra_idx = 0
    # para cada indice das letras da sequencia estrela
    while (j < len(starXSequence[0]) or letra_idx < len(starXSequence[i])):
        if starXSequence[i][letra_idx][1] != j:
            letra_idx += 1
            count += 1
        else:
            j += 1
            letra_idx += 1
            posicao_gaps[i].append(count)
            count = 0
        if letra_idx >= len(starXSequence[i]):
            j += 1
            letra_idx += 1
            posicao_gaps[i].append(count)
            count = 0

# Gera lista União das posições de gaps (gaps_agregados)
alinhamento_glogal_estrela = starXSequence[0]
# alinhamento_glogal_estrela = starXSequence[0].copy
gaps_agregados = []
for i in range(len(posicao_gaps[0])):
    maior = 0
    for lista in posicao_gaps:
        maior = max(lista[i], maior)
    gaps_agregados.append(maior)
# print(gaps_agregados)

# Gera o alinhamento estrela final com gaps unidos (alinhamento_global_estrela)
for i in range(len(gaps_agregados)-1, -1, -1):
    for _ in range(gaps_agregados[i]):
        alinhamento_glogal_estrela.insert(i, ["_", -1])
# print(alinhamento_glogal_estrela)


# Preenche alinhamento global com os elementos referentes a sequencia estrela
alinhamento_global_sequencias = []
for i in range(len(sequenceXStar)):
    aux = [[] for _ in range(len(alinhamento_glogal_estrela))]
    for idx in range(len(aux)):
        if alinhamento_glogal_estrela[idx][1] != -1:
            for tupla in sequenceXStar[i]:
                if tupla[1] == alinhamento_glogal_estrela[idx][1]:
                    aux[idx] = tupla
    alinhamento_global_sequencias.append(aux)
   
# for each in alinhamento_global_sequencias:
#     print(each)

# preenche o restante dos alinhamentos (gaps e letras pre-existentes)
for s in sequenceXStar:
    i = 0
    while (i < len(s)):
        if s[i][1] != alinhamento_glogal_estrela[i][1]:
            s.insert(i, ["_", -1])
            i+= 1
        i += 1
    for i in range(len(alinhamento_glogal_estrela) - len(s)):
        s.insert(len(s)+1, ["_", -1])

print("\n========= alinhamentos:")
for i in range(len(sequenceXStar)):
    if i == estrela_idx:
        aux = "\033[31m"
    else:
        aux = ""
    for tupla in sequenceXStar[i]:
        aux = aux + " " + tupla[0]
    if i == estrela_idx:
        aux = aux +  "\033[0m"
    print(aux)

# print("")
# print("/_/_/_/_/_/_/_/_/_/_/_/_/_/_/_/_/_/_/_/_/_/")
# print("")
# for i in range(len(starXSequence)):
#     print(f"estrela:   {starXSequence[i]}")
#     print(f"sequencia: {sequenceXStar[i]}")
#     print("==========")
