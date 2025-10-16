# Comparação de múltiplas sequências de DNA (alinhamento estrela)

Conforme visto em aula, a programação dinâmica (pa) (similaridade entre duas cadeias) não é 
utilizada para calcular a similaridade entre k cadeias (k>2), pois os custos são proibitivos. 

Ao invés disso, para comparar mais de duas cadeias usamos heurísticas. 
Dentre as heurísticas, o alinhamento estrela é uma heurística de comparação múltipla clássica:). 
Embora obtenha alinhamentos de  qualidade, não garante encontrar a similaridade das k sequências.

A etapa inicial do algoritmo é encontrar a sequência centro da estrela: 
isso é feito comparando as sequências duas à duas (usando pa), e escolhendo para o centro 
a sequência que tem maior similaridade com as demais. 

Feito isso, todas as sequências são alinhadas em relação ao centro da estrela. 
Lembre-se que uma vez traço (ou gap, ou buraco) sempre traço (ou gap, ou buraco).

## 1) Implemente o alinhamento estrela, e teste para as cadeias abaixo:

Teste 1  

s:  CGGATATAA 

t:  TTGGTATTATA

w:  TCGTATTTATAA

z:  TTTTGGATAA


Teste 2:

s:  AAGAAATTCTCAATCATTTTTATCCAAGTTTAACTTTTGGTATTATATTGAGTTTACTCATATTTT

t:  ATGAGAAGAAATTCTCAATCATTTTTATCCAAGTTAACTTTTGGTATTATATTGAGTTTACTCATATTTT

w:  AATGAGAAGAAATTCTCAATCATTTTTATCCAAGTGGTATTATATTGAGTTTACTCATATTTT


## 2) Calcule a pontuação obtida para cada um dos testes usando o esquema de pontuação SP (score-sp: soma dos pares).

PS: utilize a pontuação para duas sequências vista em aulas (do livro Meidanis e Setubal) na soma dos pares (e traço traço tem pontuação 0).
