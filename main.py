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


# ============ Alinha global
def alinha(i, j, mat, dna1, dna2, g):
    if i == 0 and j == 0:
        return [], []
    
    # 1. Movimento CIMA (Gap em dna1 / dna na linha, seq2)
    if i > 0 and mat[i][j] == mat[i-1][j] + g:
        alinha_s, alinha_t = alinha(i-1, j, mat, dna1, dna2, g)
        # Adiciona o caractere de dna2 e o gap ao FIM das listas
        alinha_s.append(dna2[i-1])
        alinha_t.append("_")
        return alinha_s, alinha_t
        
    # 2. Movimento DIAGONAL (Match/Mismatch)
    match_score = p if dna1[j-1] == dna2[i-1] else -p
    if i > 0 and j > 0 and mat[i][j] == mat[i-1][j-1] + match_score:
        alinha_s, alinha_t = alinha(i-1, j-1, mat, dna1, dna2, g)
        # Adiciona os caracteres ao FIM das listas
        alinha_s.append(dna2[i-1])
        alinha_t.append(dna1[j-1])
        return alinha_s, alinha_t
        
    # 3. Movimento ESQUERDA (Gap em dna2 / dna na coluna, seq1)
    elif j > 0 and mat[i][j] == mat[i][j-1] + g:
        alinha_s, alinha_t = alinha(i, j-1, mat, dna1, dna2, g)
        # Adiciona o gap e o caractere de dna1 ao FIM das listas
        alinha_s.append("_")
        alinha_t.append(dna1[j-1])
        return alinha_s, alinha_t
        
    return [], []

mat = [[0 for _ in range(len(sequencias))] for _ in range(len(sequencias))]

# Preenchimento da matriz de pontuação entre pares.
for i in range(0, len(sequencias)):
    for j in range(i+1, len(sequencias)):
        mat[i][j], _ = mat[j][i], _ = similaridade(sequencias[i], sequencias[j])

for i in range(0, len(sequencias)):
    mat[i][i] = 0


# Seleção da sequência "estrela".
estrela_idx = -1
max_score = 0
for j in range(len(sequencias)):
    max_score += mat[0][j]
    estrela_idx = 0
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

print(f"Sequencia estrela: {sequencias[estrela_idx]}")
print(f"Com score: {max_score}")

# Gera os alinhamentos globais com a cadeia estrela
alinhamentos = [[] for _ in range(len(sequencias))]
for i in range(len(sequencias)):
    if i != estrela_idx:
        seq_estrela = sequencias[estrela_idx]
        _, matsim = similaridade(seq_estrela, sequencias[i])
        sequencia, estrela_alinhada = alinha(len(sequencias[i]), len(seq_estrela), matsim, seq_estrela, sequencias[i], g)
        if len(alinhamentos[estrela_idx]) < len(estrela_alinhada):
            # estrela_alinhada.reverse()
            alinhamentos[estrela_idx] = estrela_alinhada
        # sequencia.reverse()
        alinhamentos[i] = sequencia


for seq_alinhada in alinhamentos:
    print(seq_alinhada)

print("===========")

for seq_alinhada in alinhamentos:
    palavra = []
    for i in range(len(alinhamentos[estrela_idx])):
        if alinhamentos[estrela_idx][len(alinhamentos[estrela_idx])-1-i] == "_" and seq_alinhada[len(seq_alinhada)-1-i] != "_":
            palavra.insert(0, "_")
        else:
            palavra.insert(0, seq_alinhada[len(seq_alinhada)-1-i])
    print(palavra)

# print("Sequência 1 (Coluna): " + "".join(alinha_t))
# print("Sequência 2 (Linha):  " + "".join(alinha_s))

