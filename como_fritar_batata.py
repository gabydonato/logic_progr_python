'''
Como fritar batata:
1. Lave e descasque as batatas.
2. Corte as batatas em palitos ou rodelas, conforme sua preferência.
3. Aqueça uma frigideira com óleo em fogo médio.
4. Coloque as batatas na frigideira e frite até que fiquem douradas e crocantes.
5. Retire as batatas da frigideira e coloque-as em um prato forrado com papel toalha para absorver o excesso de óleo.
6. Adicione sal a gosto e sirva as batatas fritas quentes.
'''
def fritar_batata(tipo_batata):
    print('🍟 Como fritar batata')
    print('1. Lave e descasque as batatas.')
    print('2. Corte as batatas em palitos ou rodelas, conforme sua preferência.')
    print('3. Aqueça uma frigideira com óleo em fogo médio.')
    print('4. Coloque as batatas na frigideira e frite até que fiquem douradas e crocantes.')
    print('5. Retire as batatas da frigideira e coloque-as em um prato forrado com papel toalha para absorver o excesso de óleo.')
    print('6. Adicione sal a gosto e sirva as batatas fritas quentes.')

    if tipo_batata.lower() == 'palito':
        resultado = 'Batata frita em palitos'
    else:
        resultado = 'Batata frita em rodelas'

    return resultado