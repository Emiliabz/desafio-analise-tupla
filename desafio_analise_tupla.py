"""
DESAFIO: Análise de Dados em uma Tupla
-------------------------------------------------------------------------
Enunciado:
Desenvolva um programa que leia quatro valores pelo teclado e
guarde-os em uma tupla. No final, mostre:

A) Quantas vezes apareceu o valor 9.
B) Em que posição foi digitado o primeiro valor 3.
C) Quais foram os números pares.

Destaques:
- Uso do método count() para contar ocorrências.
- Uso do método index() para localizar posições.
- Operador de identidade 'in' para evitar erros de busca.
-------------------------------------------------------------------------
"""

números = (int(input('Digite um número: ')),
           int(input('Digite outro número: ')),
           int(input('Digite mais um número: ')),
           int(input('Digite o último número: ')))

print(f'\nVocê digitou os valores: {números}')

print(f'O valor 9 apareceu {números.count(9)} vezes.')


if 3 in números:
    print(f'O valor 3 apareceu na {números.index(3) + 1}ª posição.')
else:
    print('O valor 3 não foi digitado em nenhuma posição.')


print('Os valores pares digitados foram: ', end='')
for n in números:
    if n % 2 == 0:
        print(n, end=' ')