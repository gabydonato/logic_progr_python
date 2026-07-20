'''
Como trocar um pneu:
1. Estacione o carro em um local seguro e plano, acione o freio de mão e desligue o motor.
2. Coloque o triângulo de sinalização a uma distância segura atrás do carro.
3. Retire o estepe, o macaco e a chave de roda do porta-malas.
4. Afrouxe os parafusos da roda com a chave de roda, mas não os remova completamente.
5. Posicione o macaco sob o ponto de apoio do carro e levante-o até que a roda esteja suspensa.
6. Remova os parafusos e a roda danificada.
7. Coloque o estepe no lugar da roda danificada e aperte os parafusos manualmente.
8. Abaixe o carro com o macaco e aperte os parafusos com a
    chave de roda em cruz, garantindo que estejam bem fixos.
9. Guarde a roda danificada, o macaco e a chave de roda no porta-malas.
10. Verifique a pressão do estepe e, se necessário, ajuste-a antes de dirigir.
11. Lembre-se de trocar o estepe pelo pneu danificado o mais rápido possível.
'''
def trocar_pneu(tipo_pneu):
    print('🚗 Como trocar um pneu')
    print('1. Estacione o carro em um local seguro e plano, acione o freio de mão e desligue o motor.')
    print('2. Coloque o triângulo de sinalização a uma distância segura atrás do carro.')
    print('3. Retire o estepe, o macaco e a chave de roda do porta-malas.')
    print('4. Afrouxe os parafusos da roda com a chave de roda, mas não os remova completamente.')
    print('5. Posicione o macaco sob o ponto de apoio do carro e levante-o até que a roda esteja suspensa.')
    print('6. Remova os parafusos e a roda danificada.')
    print('7. Coloque o estepe no lugar da roda danificada e aperte os parafusos manualmente.')
    print('8. Abaixe o carro com o macaco e aperte os parafusos com a chave de roda em cruz, garantindo que estejam bem fixos.')
    print('9. Guarde a roda danificada, o macaco e a chave de roda no porta-malas.')
    print('10. Verifique a pressão do estepe e, se necessário, ajuste-a antes de dirigir.')
    print('11. Lembre-se de trocar o estepe pelo pneu danificado o mais rápido possível.')

    if tipo_pneu.lower() == 'limpo':
        resultado = 'pneu limpo'
    else:
        resultado = 'pneu sujo'

    return resultado