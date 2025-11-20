from random import *

def criar_quadro():
    global quadro
    quadro =    [[1, 2, 3],
                [4, 5, 6],
                [7, 8, 9]]

def exibir_quadro():
    print(10*'-')
    for linha in quadro:
        for coluna in linha:
            print(coluna, end=' | ')
        print(end='\n')
        print(10*'-')
    print(' ')

def processar_jogada(jogada):
    for linha in quadro:
        for coluna in linha:
            if coluna == jogada:
                quadro[quadro.index(linha)][linha.index(coluna)] = 'X'
                return quadro

def pode_jogar(linha, coluna):
    if quadro[linha][coluna] != 'X' and quadro[linha][coluna] != 'O':
        return True
    else:
        return False

def processar_IA_ataque():
    if pode_jogar(1, 1):
        quadro[1][1] = 'O'
        return True
    else:
        for linha in range(3):
            if quadro[linha][0] == quadro[linha][1] or \
               quadro[linha][1] == quadro[linha][2] or \
               quadro[linha][0] == quadro[linha][2]:
                if quadro[linha][0] != 'X' and \
                   quadro[linha][1] != 'X' and \
                   quadro[linha][2] != 'X':
                    quadro[linha][0] = 'O'
                    quadro[linha][1] = 'O'
                    quadro[linha][2] = 'O'
                    return 'Sim'
            for coluna in range(3):
                if quadro[0][coluna] == quadro[1][coluna] or \
                   quadro[1][coluna] == quadro[2][coluna] or \
                   quadro[0][coluna] == quadro[2][coluna]:
                    if quadro[0][coluna] != 'X' and \
                       quadro[1][coluna] != 'X' and \
                       quadro[2][coluna] != 'X':
                        quadro[0][coluna] = 'O'
                        quadro[1][coluna] = 'O'
                        quadro[2][coluna] = 'O'
                        return 'Sim'
        if quadro[0][0] == quadro[1][1] or \
           quadro[1][1] == quadro[2][2] or \
           quadro[0][0] == quadro[2][2]:
            if quadro[0][0] != 'X' and \
               quadro[1][1] != 'X' and \
               quadro[2][2] != 'X':
                quadro[0][0] = 'O'
                quadro[1][1] = 'O'
                quadro[2][2] = 'O'
                return 'Sim'
        elif quadro[0][2] == quadro[1][1] or \
             quadro[1][1] == quadro[2][0] or \
             quadro[0][2] == quadro[2][0]:
            if quadro[0][2] != 'X' and \
               quadro[1][1] != 'X' and \
               quadro[2][0] != 'X':
                quadro[0][2] = 'O'
                quadro[1][1] = 'O'
                quadro[2][0] = 'O'
                return 'Sim'
        while True:
            options = []
            for linha in range(3):
                for coluna in range(3):
                    if pode_jogar(linha, coluna):
                        options.append((linha, coluna))
            linha, coluna = choice(options)
            quadro[linha][coluna] = 'O'
            return

def processar_IA_defesa():
    for linha in range(3):
        if (quadro[linha][0] == 'X' and quadro[linha][1] == 'X') or \
           (quadro[linha][1] == 'X' and quadro[linha][2] == 'X') or \
           (quadro[linha][0] == 'X' and quadro[linha][2] == 'X'):
            if pode_jogar(linha, 0):
                quadro[linha][0] = 'O'
                return 'Sim'
            if pode_jogar(linha, 1):
                quadro[linha][1] = 'O'
                return 'Sim'
            if pode_jogar(linha, 2):
                quadro[linha][2] = 'O'
                return 'Sim'
                
    for coluna in range(3):
        if (quadro[0][coluna] == 'X' and quadro[1][coluna] == 'X') or \
           (quadro[1][coluna] == 'X' and quadro[2][coluna] == 'X') or \
           (quadro[0][coluna] == 'X' and quadro[2][coluna] == 'X'):
            if pode_jogar(0, coluna):
                quadro[0][coluna] = 'O'
                return 'Sim'
            if pode_jogar(1, coluna):
                quadro[1][coluna] = 'O'
                return 'Sim'
            if pode_jogar(2, coluna):
                quadro[2][coluna] = 'O'
                return 'Sim'
    if (quadro[0][0] == 'X' and quadro[1][1] == 'X') or \
       (quadro[1][1] == 'X' and quadro[2][2] == 'X') or \
       (quadro[0][0] == 'X' and quadro[2][2] == 'X'):
        if pode_jogar(0, 0):
            quadro[0][0] = 'O'
            return 'Sim'
        if pode_jogar(1, 1):
            quadro[1][1] = 'O'
            return 'Sim'
        if pode_jogar(2, 2):
            quadro[2][2] = 'O'
            return 'Sim'
    elif (quadro[0][2] == 'X' and quadro[1][1] == 'X') or \
       (quadro[1][1] == 'X' and quadro[2][0] == 'X') or \
       (quadro[2][0] == 'X' and quadro[0][2] == 'X'):
        if pode_jogar(0, 2):
            quadro[0][2] = 'O'
            return 'Sim'
        if pode_jogar(1, 1):
            quadro[1][1] = 'O'
            return 'Sim'
        if pode_jogar(2, 0):
            quadro[2][0] = 'O'
            return 'Sim'
    
def processar_IA():
    print('IA Jogou')
    jogou = processar_IA_defesa()
    if jogou != 'Sim':
        processar_IA_ataque()

def validar_vitoria():
    for linha in range(3):
        if quadro[linha][0] == quadro[linha][1] and quadro[linha][1] == quadro[linha][2]:
            return True
        for coluna in range(3):
            if quadro[0][coluna] == quadro[1][coluna] and quadro[1][coluna] == quadro[2][coluna]:
                return True
    if quadro[0][0] == quadro[1][1] and quadro[1][1] == quadro[2][2]:
        return True
    elif quadro[0][2] == quadro[1][1] and quadro[1][1] == quadro[2][0]:
        return True
        
def validar_velha():
    for linha in range(3):
        for coluna in range(3):
            if quadro[linha][coluna] != 'X' and quadro[linha][coluna] != 'O':
                return False
    return True

def main():
    criar_quadro()
    exibir_quadro()
    resultado = 'Jogo deu Velha'
    for rodadas in range(5):
        jogada = int(input('Sua vez\nQual sua jogada?: '))
        processar_jogada(jogada)
        exibir_quadro()
        if validar_velha():
            break
        if validar_vitoria():
            resultado = 'Você venceu!'
            break
        print('A IA jogou:')
        processar_IA()
        exibir_quadro()
        if validar_velha():
            break
        if validar_vitoria():
            resultado = 'Você perdeu OTÁRIO AHAhahAhAH!'
            break
    print(resultado)
    
main()


