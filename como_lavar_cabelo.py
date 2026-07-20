'''
Como lavar o cabelo:
1. Molhe o cabelo com água morna.
2. Aplique shampoo e massageie suavemente o couro cabeludo.
3. Enxágue bem com água fria.
4. Aplique condicionador nos comprimentos e pontas do cabelo.
5. Enxágue novamente com água fria.
6. Se desejar, aplique um leave-in ou óleo para proteção.
'''
def lavar_cabelo(tipo_cabelo):
    print('💇‍♀️ Como lavar o cabelo')
    print('1. Molhe o cabelo com água morna.')
    print('2. Aplique shampoo e massageie suavemente o couro cabeludo.')
    print('3. Enxágue bem com água fria.')
    print('4. Aplique condicionador nos comprimentos e pontas do cabelo.')
    print('5. Enxágue novamente com água fria.')
    print('6. Se desejar, aplique um leave-in ou óleo para proteção.')

    if tipo_cabelo.lower() == 'limpo':
        resultado = 'cabelo limpo'
    else:
        resultado = 'cabelo sujo'

    return resultado