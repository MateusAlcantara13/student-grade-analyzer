def formatar_entradaNum (quantidadeAlu):
    return int(quantidadeAlu.strip())

def inserir_notasAme (quantAlunos):

    notas = []

    for i in range(quantAlunos):
        nota = 



#fluxo principal
quantAlunos = formatar_entradaNum(input("Insira a quantidade de alunos: "))
escala = formatar_entradaNum(input("Insira a escala de notas: "))
print('\n╔══════════════════════════════════════════════════════════╗')
print('║                    ESCALA DE NOTAS                       ║')
print('╠══════════════════════════════════════════════════════════╣')
print('║  1 → Escala Brasileira  (0 a 10)                         ║')
print('║  2 → Escala Americana   (0 a 100)                        ║')
print('╚══════════════════════════════════════════════════════════╝')


print(f'{quantAlunos}')