import sys

if len(sys.argv) < 3:
    exit("""Informe o nome dos arquivos contendo as sequências de DNA.\n
         Formato: python main.py [FILE_1] [FILE_2]
         [FILE_1] - File name 1(path)\n
         [FILE_2] - File name 2(path)\n
         Exemplo: python3 main.py seq1.txt seq2.txt""")

filename1 = sys.argv[1]
filename2 = sys.argv[2]
# Pontuação de Gap
g = -2 
p = 1

try:
    with open(filename1, "r", encoding="utf-8") as my_file:
        dna1 = my_file.read().strip() # Use .strip() para remover espaços em branco e novas linhas
        dna1 = dna1.replace("\n", "")
except FileNotFoundError:
    print(f'Arquivo {filename1} não encontrado.')
    sys.exit(1)
try:
    with open(filename2, "r", encoding="utf-8") as my_file:
        dna2 = my_file.read().strip() # Use .strip() para remover espaços em branco e novas linhas
        dna2 = dna2.replace("\n", "")
except FileNotFoundError:
    print(f'Arquivo {filename2} não encontrado.')
    sys.exit(1)

def complemento(base):
    dict_complemento = {"A": "T", "T": "A", "C": "G", "G": "C"}
    return dict_complemento[base]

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


col = len(dna1) + 1
lin = len(dna2) + 1

# Matriz de Pontuações
matglobal = [[0 for _ in range(col)] for _ in range(lin)]

for l in range(lin):
    for c in range(col):
        if l == 0 or c == 0:
            # Inicialização da primeira linha/coluna
            matglobal[l][c] = g * (l + c) 
        else:
            # Pontuação para Match/Mismatch (diagonal)
            match_mismatch_score = p if dna1[c-1] == dna2[l-1] else -p
            
            # Opções de movimento (global)
            score_diag = matglobal[l-1][c-1] + match_mismatch_score
            score_up = matglobal[l-1][c] + g
            score_left = matglobal[l][c-1] + g

            # Valor máximo
            matglobal[l][c] = max(score_up, score_diag, score_left)



i = len(dna2)
j = len(dna1)
alinha_s, alinha_t = alinha(i, j, matglobal, dna1, dna2, g)

print("\n--- Resultado do Alinhamento Global ---")
print(f"Similaridade das sequências (Score Máximo): {matglobal[i][j]}")
print("Sequência 1 (Coluna): " + "".join(alinha_t))
print("Sequência 2 (Linha):  " + "".join(alinha_s))

