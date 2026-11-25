import random
import time

baralho_espera = []
baralho_tarot = [
    {'Nome': 'I - O Mago', 'Poder de Transformação': 80, 'Velocidade de Ação': 85, 'Mistério (Oculto)': 80, 'Força Cármica': 40, 'Equilíbrio (Estabilidade)': 60},
    {'Nome': 'II - A Sacerdotisa', 'Poder de Transformação': 50, 'Velocidade de Ação': 10, 'Mistério (Oculto)': 99, 'Força Cármica': 80, 'Equilíbrio (Estabilidade)': 85},
    {'Nome': 'III - A Imperatriz', 'Poder de Transformação': 70, 'Velocidade de Ação': 60, 'Mistério (Oculto)': 60, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 80},
    {'Nome': 'IV - O Imperador', 'Poder de Transformação': 60, 'Velocidade de Ação': 30, 'Mistério (Oculto)': 20, 'Força Cármica': 60, 'Equilíbrio (Estabilidade)': 95},
    {'Nome': 'V - O Hierofante', 'Poder de Transformação': 40, 'Velocidade de Ação': 20, 'Mistério (Oculto)': 75, 'Força Cármica': 70, 'Equilíbrio (Estabilidade)': 80},
    {'Nome': 'VI - Os Enamorados', 'Poder de Transformação': 70, 'Velocidade de Ação': 50, 'Mistério (Oculto)': 50, 'Força Cármica': 80, 'Equilíbrio (Estabilidade)': 65},
    {'Nome': 'VII - O Carro', 'Poder de Transformação': 75, 'Velocidade de Ação': 95, 'Mistério (Oculto)': 30, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 70},
    {'Nome': 'VIII - A Força', 'Poder de Transformação': 65, 'Velocidade de Ação': 40, 'Mistério (Oculto)': 40, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 90},
    {'Nome': 'IX - O Eremita', 'Poder de Transformação': 50, 'Velocidade de Ação': 10, 'Mistério (Oculto)': 85, 'Força Cármica': 70, 'Equilíbrio (Estabilidade)': 75},
    {'Nome': 'X - A Roda da Fortuna', 'Poder de Transformação': 90, 'Velocidade de Ação': 90, 'Mistério (Oculto)': 70, 'Força Cármica': 100, 'Equilíbrio (Estabilidade)': 30},
    {'Nome': 'XI - A Justiça', 'Poder de Transformação': 60, 'Velocidade de Ação': 40, 'Mistério (Oculto)': 30, 'Força Cármica': 95, 'Equilíbrio (Estabilidade)': 100},
    {'Nome': 'XII - O Enforcado', 'Poder de Transformação': 70, 'Velocidade de Ação': 5, 'Mistério (Oculto)': 80, 'Força Cármica': 85, 'Equilíbrio (Estabilidade)': 40},
    {'Nome': 'XIII - A Morte', 'Poder de Transformação': 95, 'Velocidade de Ação': 70, 'Mistério (Oculto)': 70, 'Força Cármica': 90, 'Equilíbrio (Estabilidade)': 20},
    {'Nome': 'XIV - A Temperança', 'Poder de Transformação': 60, 'Velocidade de Ação': 30, 'Mistério (Oculto)': 60, 'Força Cármica': 60, 'Equilíbrio (Estabilidade)': 100},
    {'Nome': 'XV - O Diabo', 'Poder de Transformação': 80, 'Velocidade de Ação': 60, 'Mistério (Oculto)': 70, 'Força Cármica': 90, 'Equilíbrio (Estabilidade)': 15},
    {'Nome': 'XVI - A Torre', 'Poder de Transformação': 98, 'Velocidade de Ação': 85, 'Mistério (Oculto)': 40, 'Força Cármica': 95, 'Equilíbrio (Estabilidade)': 5},
    {'Nome': 'XVII - A Estrela', 'Poder de Transformação': 65, 'Velocidade de Ação': 50, 'Mistério (Oculto)': 75, 'Força Cármica': 60, 'Equilíbrio (Estabilidade)': 95},
    {'Nome': 'XVIII - A Lua', 'Poder de Transformação': 50, 'Velocidade de Ação': 30, 'Mistério (Oculto)': 95, 'Força Cármica': 75, 'Equilíbrio (Estabilidade)': 20},
    {'Nome': 'XIX - O Sol', 'Poder de Transformação': 90, 'Velocidade de Ação': 80, 'Mistério (Oculto)': 30, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 85},
    {'Nome': 'XX - O Julgamento', 'Poder de Transformação': 95, 'Velocidade de Ação': 70, 'Mistério (Oculto)': 60, 'Força Cármica': 95, 'Equilíbrio (Estabilidade)': 60},
    {'Nome': 'XXI - O Mundo', 'Poder de Transformação': 100, 'Velocidade de Ação': 60, 'Mistério (Oculto)': 80, 'Força Cármica': 80, 'Equilíbrio (Estabilidade)': 100},
    {'Nome': 'Pajem de Paus', 'Poder de Transformação': 40, 'Velocidade de Ação': 70, 'Mistério (Oculto)': 30, 'Força Cármica': 20, 'Equilíbrio (Estabilidade)': 50},
    {'Nome': 'Cavaleiro de Paus', 'Poder de Transformação': 60, 'Velocidade de Ação': 90, 'Mistério (Oculto)': 20, 'Força Cármica': 30, 'Equilíbrio (Estabilidade)': 30},
    {'Nome': 'Rainha de Paus', 'Poder de Transformação': 70, 'Velocidade de Ação': 75, 'Mistério (Oculto)': 40, 'Força Cármica': 40, 'Equilíbrio (Estabilidade)': 60},
    {'Nome': 'Rei de Paus', 'Poder de Transformação': 75, 'Velocidade de Ação': 80, 'Mistério (Oculto)': 30, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 70},
    {'Nome': 'Pajem de Copas', 'Poder de Transformação': 30, 'Velocidade de Ação': 40, 'Mistério (Oculto)': 60, 'Força Cármica': 30, 'Equilíbrio (Estabilidade)': 55},
    {'Nome': 'Cavaleiro de Copas', 'Poder de Transformação': 50, 'Velocidade de Ação': 60, 'Mistério (Oculto)': 50, 'Força Cármica': 40, 'Equilíbrio (Estabilidade)': 50},
    {'Nome': 'Rainha de Copas', 'Poder de Transformação': 60, 'Velocidade de Ação': 30, 'Mistério (Oculto)': 85, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 70},
    {'Nome': 'Rei de Copas', 'Poder de Transformação': 65, 'Velocidade de Ação': 40, 'Mistério (Oculto)': 75, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 80},
    {'Nome': 'Pajem de Espadas', 'Poder de Transformação': 45, 'Velocidade de Ação': 80, 'Mistério (Oculto)': 30, 'Força Cármica': 30, 'Equilíbrio (Estabilidade)': 40},
    {'Nome': 'Cavaleiro de Espadas', 'Poder de Transformação': 70, 'Velocidade de Ação': 95, 'Mistério (Oculto)': 20, 'Força Cármica': 40, 'Equilíbrio (Estabilidade)': 20},
    {'Nome': 'Rainha de Espadas', 'Poder de Transformação': 75, 'Velocidade de Ação': 60, 'Mistério (Oculto)': 40, 'Força Cármica': 60, 'Equilíbrio (Estabilidade)': 50},
    {'Nome': 'Rei de Espadas', 'Poder de Transformação': 80, 'Velocidade de Ação': 70, 'Mistério (Oculto)': 30, 'Força Cármica': 60, 'Equilíbrio (Estabilidade)': 65},
    {'Nome': 'Pajem de Ouros', 'Poder de Transformação': 35, 'Velocidade de Ação': 20, 'Mistério (Oculto)': 20, 'Força Cármica': 20, 'Equilíbrio (Estabilidade)': 70},
    {'Nome': 'Cavaleiro de Ouros', 'Poder de Transformação': 40, 'Velocidade de Ação': 15, 'Mistério (Oculto)': 20, 'Força Cármica': 30, 'Equilíbrio (Estabilidade)': 85},
    {'Nome': 'Rainha de Ouros', 'Poder de Transformação': 55, 'Velocidade de Ação': 25, 'Mistério (Oculto)': 30, 'Força Cármica': 40, 'Equilíbrio (Estabilidade)': 90},
    {'Nome': 'Rei de Ouros', 'Poder de Transformação': 60, 'Velocidade de Ação': 30, 'Mistério (Oculto)': 25, 'Força Cármica': 50, 'Equilíbrio (Estabilidade)': 95},
]
baralho_ordem_paranormal = []

# maos_jogadores[0] é a mão do jogador 1 e maos_jogadores[1] é a mão do jogador 2
maos_jogadores = [[], []]


# ---------------------------------------------------------------
# Funções de apoio
# ---------------------------------------------------------------

def pedir_inteiro(texto, validos):
    # Pede um número até o usuário digitar um valor que esteja em 'validos'.
    # Evita que o programa quebre se alguém digitar letra ou número inválido.
    while True:
        try:
            valor = int(input(texto))
        except ValueError:
            print('Digite apenas números!')
            continue
        if valor in validos:
            return valor
        print('Opção inválida!')


def limpar_tela():
    # Joga o texto anterior para fora da tela (útil no multiplayer,
    # para um jogador não ver a carta do outro).
    print('\n' * 40)


def lista_atributos(carta):
    # Retorna só os nomes dos atributos (tudo menos o 'Nome').
    atributos = []
    for chave in carta:
        if chave != 'Nome':
            atributos.append(chave)
    return atributos


# ---------------------------------------------------------------
# Menus
# ---------------------------------------------------------------

def selecionar_modo_jogo():
    return pedir_inteiro('''
    (1) Singleplayer
    (2) Multiplayer
    Selecione um modo: 
    ''', [1, 2])


def selecionar_baralho():
    return pedir_inteiro('''
    (1) Tarot
    (2) Ordem Paranormal
    Selecione um baralho: 
    ''', [1, 2])


def verificar():
    modo_jogo = selecionar_modo_jogo()
    if modo_jogo == 1:
        print('Modo Singleplayer')
    else:
        print('Modo Multiplayer')

    baralho = []
    while len(baralho) == 0:
        opcao_baralho = selecionar_baralho()
        if opcao_baralho == 1:
            print('Tarot')
            baralho = baralho_tarot
        else:
            print('Ordem Paranormal')
            baralho = baralho_ordem_paranormal
        if len(baralho) == 0:
            print('Esse baralho ainda está vazio! Escolha outro.')

    return modo_jogo, baralho


def embaralhar(baralho):
    copia = baralho[:]          # copia para não alterar o baralho original
    random.shuffle(copia)
    meio = len(copia) // 2
    return [copia[:meio], copia[meio:]]     # [mão do jogador 1, mão do jogador 2]


# ---------------------------------------------------------------
# Mostrar carta e escolher atributo
# ---------------------------------------------------------------

def mostrar_carta(carta, dono):
    print(f'''
{'-'*60}
| Carta de {dono}: {carta['Nome']:<35}
{'-'*60}''')
    i = 1
    for atributo in lista_atributos(carta):
        print(f'| ({i}) {atributo:<35}| {carta[atributo]:>15} |')
        i += 1
    print('-' * 60)


def humano_escolher_atributo(carta):
    atributos = lista_atributos(carta)
    escolha = pedir_inteiro('Selecione um atributo: ', range(1, len(atributos) + 1))
    return atributos[escolha - 1]


def maquina_escolher_atributo(carta):
    # A máquina escolhe o atributo mais forte da carta dela.
    atributos = lista_atributos(carta)
    melhor = atributos[0]
    for atributo in atributos:
        if carta[atributo] > carta[melhor]:
            melhor = atributo
    return melhor


# ---------------------------------------------------------------
# Uma rodada
# ---------------------------------------------------------------

def rodada(numero, vez, modo_jogo, nomes):
    # 'vez' é o índice de quem escolhe o atributo (0 = jogador 1, 1 = jogador 2).
    # As cartas da rodada são sempre as do TOPO de cada mão (posição 0).
    # cartas[0] = carta do jogador 1 | cartas[1] = carta do jogador 2
    cartas = [maos_jogadores[0][0], maos_jogadores[1][0]]

    print(f"\n{'*'*20} {f'RODADA {numero}':^18} {'*'*20}")
    print(f'{nomes[0]}: {len(maos_jogadores[0])} cartas | {nomes[1]}: {len(maos_jogadores[1])} cartas | '
          f'Baralho de espera: {len(baralho_espera)}')
    time.sleep(0.5)

    # ----- escolha do atributo -----
    if modo_jogo == 2:
        # Multiplayer: só o jogador da vez vê a carta dele.
        limpar_tela()
        input(f'{nomes[vez]}, é a sua vez! Só quem vai jogar deve olhar a tela. Pressione ENTER...')
        mostrar_carta(cartas[vez], nomes[vez])
        atributo = humano_escolher_atributo(cartas[vez])
        limpar_tela()
    else:
        # Singleplayer: o humano (jogador 1) sempre vê a carta dele.
        mostrar_carta(cartas[0], nomes[0])
        if vez == 0:
            atributo = humano_escolher_atributo(cartas[0])
        else:
            atributo = maquina_escolher_atributo(cartas[1])
            print(f'{nomes[1]} escolheu o atributo: {atributo}')
            time.sleep(1)

    print(f'Atributo selecionado: {atributo}')
    time.sleep(1)

    # ----- comparação -----
    valores = [cartas[0][atributo], cartas[1][atributo]]
    print(f'\n{nomes[0]} - {cartas[0]["Nome"]}: {valores[0]}')
    print(f'{nomes[1]} - {cartas[1]["Nome"]}: {valores[1]}')
    time.sleep(1.5)

    # Tira as duas cartas do topo de cada mão.
    for mao in maos_jogadores:
        mao.pop(0)

    if valores[0] == valores[1]:
        # Empate: as cartas vão para o baralho de espera e quem escolheu continua escolhendo.
        baralho_espera.extend(cartas)
        print(f'\n{"-"*60}\n| Empate na rodada {numero}! As cartas foram para o baralho de espera. |\n{"-"*60}')
    else:
        if valores[0] > valores[1]:
            vencedor = 0
        else:
            vencedor = 1
        # O vencedor coloca as duas cartas (e as do baralho de espera) no FIM da mão dele.
        # (1 - vencedor) é o índice do outro jogador: 1 - 0 = 1 e 1 - 1 = 0.
        maos_jogadores[vencedor].extend([cartas[vencedor], cartas[1 - vencedor]] + baralho_espera)
        baralho_espera.clear()
        vez = vencedor
        print(f'\n{"-"*40}\n| {nomes[vencedor]} venceu a rodada {numero}! |\n{"-"*40}')

    time.sleep(2)
    return vez


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------

modo_jogo, baralho = verificar()
maos_jogadores = embaralhar(baralho)

# nomes[0] é o nome do jogador 1 e nomes[1] é o nome do jogador 2
if modo_jogo == 1:
    nomes = ['Jogador 1', 'Máquina']
else:
    nomes = ['Jogador 1', 'Jogador 2']

vez = 0
numero = 1
while len(maos_jogadores[0]) > 0 and len(maos_jogadores[1]) > 0:
    vez = rodada(numero, vez, modo_jogo, nomes)
    numero += 1

print('\n' + '=' * 60)
if len(maos_jogadores[0]) > 0:
    print(f'{nomes[0]} venceu o jogo!')
elif len(maos_jogadores[1]) > 0:
    print(f'{nomes[1]} venceu o jogo!')
else:
    print('O jogo terminou empatado!')
print('=' * 60)