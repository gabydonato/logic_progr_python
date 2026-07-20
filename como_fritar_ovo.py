'''
Como fritar um ovo:
1. Aqueça uma frigideira em fogo médio e adicione um pouco de óleo ou manteiga.
2.quebre o ovo em uma tigela pequena e, em seguida, despeje-o cuidadosamente na frigideira.
3. Frite o ovo, até a gema estar do seu agrado(mole ou firme).
4. Adicione sal.
'''
def fritar_ovo(tipo_gema):
    print('🍳 Como fritar um ovo')
    print('1. Aqueça uma frigideira em fogo médio e adicione um pouco de óleo ou manteiga.')
    print('2. Quebre o ovo em uma tigela pequena e, em seguida, despeje-o cuidadosamente na frigideira.')
    print('3. Frite o ovo, até a gema estar do seu agrado(mole ou firme).')
    print('4. Adicione sal.')
    print('5. Sirva o ovo frito com acompanhamento de sua preferência.')

    if tipo_gema.lower == 'mole':
        resultado = 'Ovo frito mole'
    else:
        resultado = 'Ovo frito firme'

    return resultado