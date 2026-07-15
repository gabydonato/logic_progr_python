'''
Como fazer um bolo (especificamente de chocolate):
pegue os seguintes ingredientes:
- 2 xícaras de farinha de trigo
- 1 xícara de açúcar
- 1/2 xícara de cacau em pó
- 1 colher de chá de fermento em pó
- Coloque uma pitada de sal.
- 1 xícara de leite
- 1/2 xícara de óleo
- 2 ovos
Modo de preparo:
1. Pré-aqueça o forno a 180°C.
2. Em uma tigela grande, misture a farinha, o açúcar, o cacau em pó, o fermento e o sal.
3. Em outra tigela, bata os ovos, o leite e o óleo até ficar homogêneo.
4. Adicione a mistura líquida à mistura seca e mexa até ficar bem incorporado.
5. Despeje a massa em uma forma untada e enfarinhada.
6. Leve ao forno por cerca de 30-35 minutos ou até que um palito inserido no centro do bolo saia limpo.
Para a cobertura, você pode derreter chocolate e misturar com creme de leite, ou fazer uma ganache simples. Depois de assado, deixe o bolo esfriar antes de aplicar a cobertura.
Assim, seu bolo está pronto.
'''
def fazer_bolo(tipo_sabor):
    print('🎂 Como fazer um bolo')
    print('1. Pré-aqueça o forno a 180°C.')
    print('2. Em uma tigela grande, misture os ingredientes até ficar homogêneo e bem incorporado.')
    print('3. Despeje a massa em uma forma untada e enfarinhada.')
    print('4. Leve ao forno por cerca de 30-35 minutos ou até que um palito inserido no centro do bolo saia limpo.')
    print('5. Para a cobertura, você pode derreter chocolate e misturar com creme de leite, ou fazer uma ganache')
    print('6. Depois de assado, deixe o bolo esfriar antes de aplicar a cobertura.')



    if tipo_sabor.lower == 'chocolate':
        resultado = 'Bolo de chocolate'
    else:
        resultado = 'Bolo de outro sabor'

    return resultado 
