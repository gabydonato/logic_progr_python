'''
Como fazer um hambúrguer:
1. Pegue os seguintes ingredientes:
- Hambúrguer congelado ou 500g de carne moída (patinho ou acém), pão de sua preferência e os adicionais que desejar (queijo, alface, tomate, cebola, picles, etc.).
Se estiver usando carne moída, tempere o hambúrguer e modele os com as mãos.
2. Aqueça uma frigideira em fogo médio e adicione um pouco de óleo ou manteiga.
3. Coloque o hambúrguer na frigideira e cozinhe por cerca de 3-4 minutos de cada lado, até que esteja bem dourado e cozido por dentro.
4. Se desejar, adicione uma fatia de queijo sobre o hambúrguer nos últimos minutos de cozimento para que derreta.
5. Depois, monte o seu pão com o hambúrguer e os adicionais de sua preferência.
'''
def fazer_hamburguer(tipo_carne):
    print('🍔 Como fazer um hambúrguer')
    print('1. Pegue os seguintes ingredientes:')
    print('- Hambúrguer congelado ou 500g de carne moída (patinho ou acém), pão de sua preferência e os adicionais que desejar (queijo, alface, tomate, cebola, picles, etc.).')
    print('Se estiver usando carne moída, tempere o hambúrguer e modele os com as mãos.')
    print('2. Aqueça uma frigideira em fogo médio e adicione um pouco de óleo ou manteiga.')
    print('3. Coloque o hambúrguer na frigideira e cozinhe por cerca de 3-4 minutos de cada lado, até que esteja bem dourado e cozido por dentro.')
    print('4. Se desejar, adicione uma fatia de queijo sobre o hambúrguer nos últimos minutos de cozimento para que derreta.')
    print('5. Depois, monte o seu pão com o hambúrguer e os adicionais de sua preferência.')

    if tipo_carne.lower() == 'carne moída':
        resultado = 'Hambúrguer feito com carne moída'
    else:
        resultado = 'Hambúrguer feito com hambúrguer congelado'

    return resultado