import random
import time

# ---------------------------------------------------------------
# Arquivos usados pelo jogo
# ---------------------------------------------------------------
ARQUIVO_RANKING = 'ranking.txt'

# ---------------------------------------------------------------
# Estruturas de dados principais (exigidas pelo enunciado)
# ---------------------------------------------------------------

# Matriz (lista de listas) de temas. Cada sublista tem, nesta ordem:
# [opção numérica, nome de exibição, nome do arquivo .txt]
temas = [
    ["1", "Tarot", "tarot.txt"],
    ["2", "Ordem Paranormal", "ordem_paranormal.txt"],
]

# Baralho 1 - Tarot: lista de dicionários (nome do atributo -> valor).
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

# Baralho 2 - Ordem Paranormal: usa os 5 atributos do sistema do RPG.
# Os valores são inventados para o jogo (não são os da ficha oficial).
baralho_ordem_paranormal = [
    {'Nome': 'Agatha Volkomenn', 'Agilidade': 45, 'Força': 30, 'Intelecto': 90, 'Presença': 80, 'Vigor': 50},
    {'Nome': 'Gabriel Opspor', 'Agilidade': 50, 'Força': 40, 'Intelecto': 60, 'Presença': 45, 'Vigor': 55},
    {'Nome': 'Thiago Fritz', 'Agilidade': 55, 'Força': 70, 'Intelecto': 65, 'Presença': 85, 'Vigor': 95},
    {'Nome': 'Oliver', 'Agilidade': 70, 'Força': 50, 'Intelecto': 55, 'Presença': 75, 'Vigor': 60},
    {'Nome': 'Kaiser', 'Agilidade': 65, 'Força': 85, 'Intelecto': 50, 'Presença': 70, 'Vigor': 90},
    {'Nome': 'Erin Parker', 'Agilidade': 80, 'Força': 45, 'Intelecto': 60, 'Presença': 90, 'Vigor': 35},
    {'Nome': 'Alexsander Kothe', 'Agilidade': 60, 'Força': 55, 'Intelecto': 70, 'Presença': 50, 'Vigor': 30},
    {'Nome': 'Kenan Thomas', 'Agilidade': 55, 'Força': 60, 'Intelecto': 65, 'Presença': 45, 'Vigor': 30},
    {'Nome': 'Luciano Carvalho', 'Agilidade': 50, 'Força': 65, 'Intelecto': 60, 'Presença': 60, 'Vigor': 70},
    {'Nome': 'Fernando Carvalho', 'Agilidade': 60, 'Força': 50, 'Intelecto': 70, 'Presença': 65, 'Vigor': 60},
    {'Nome': 'Anthony Scelto', 'Agilidade': 65, 'Força': 55, 'Intelecto': 75, 'Presença': 55, 'Vigor': 50},
    {'Nome': 'Álvaro Augusto', 'Agilidade': 55, 'Força': 60, 'Intelecto': 70, 'Presença': 60, 'Vigor': 55},
    {'Nome': 'Joui Jouki', 'Agilidade': 75, 'Força': 60, 'Intelecto': 80, 'Presença': 85, 'Vigor': 70},
    {'Nome': 'Kian', 'Agilidade': 70, 'Força': 75, 'Intelecto': 100, 'Presença': 100, 'Vigor': 95},
    {'Nome': 'Elizabeth Webber', 'Agilidade': 60, 'Força': 45, 'Intelecto': 75, 'Presença': 65, 'Vigor': 55},
    {'Nome': 'Cesar Cohen', 'Agilidade': 70, 'Força': 70, 'Intelecto': 60, 'Presença': 55, 'Vigor': 65},
    {'Nome': 'Arthur Cervero', 'Agilidade': 65, 'Força': 60, 'Intelecto': 70, 'Presença': 70, 'Vigor': 60},
]

# Os baralhos acima, na MESMA ordem da matriz 'temas'
# (baralhos_embutidos[0] é o do tema 1, baralhos_embutidos[1] é o do tema 2).
baralhos_embutidos = [baralho_tarot, baralho_ordem_paranormal]

# Monte de espera: recebe as cartas quando há empate.
baralho_espera = []

# Única estrutura que guarda as cartas dos jogadores:
# maos_dos_jogadores[0] = cartas do Jogador 1
# maos_dos_jogadores[1] = cartas do Jogador 2
maos_dos_jogadores = [[], []]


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


def pedir_nome(texto, nome_proibido=''):
    # Pede um nome que não seja vazio e que seja diferente de 'nome_proibido'
    # (usado no multiplayer para os dois jogadores não terem o mesmo nome).
    while True:
        nome = input(texto).strip()
        nome = nome.replace(';', '')    # o ';' separa os campos nos arquivos
        if nome == '':
            print('O nome não pode ficar vazio!')
        elif nome.lower() == nome_proibido.lower():
            print('Esse nome já está em uso pelo outro jogador!')
        else:
            return nome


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
# Manipulação de arquivos: cartas
# ---------------------------------------------------------------

def criar_arquivo_baralho(nome_arquivo, baralho):
    # Cria o arquivo .txt de um baralho a partir da lista de dicionários,
    # mas só se ele ainda não existir (se já existir, não mexe: dá para editar as cartas nele).
    # Formato: 1ª linha = nomes das colunas; demais linhas = uma carta por linha.
    try:
        with open(nome_arquivo, 'r', encoding='utf-8'):
            return
    except FileNotFoundError:
        pass

    atributos = lista_atributos(baralho[0])
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        cabecalho = 'Nome'
        for atributo in atributos:
            cabecalho += ';' + atributo
        arquivo.write(cabecalho + '\n')
        for carta in baralho:
            linha = carta['Nome']
            for atributo in atributos:
                linha += ';' + str(carta[atributo])
            arquivo.write(linha + '\n')


def carregar_baralho(nome_arquivo):
    # Lê um arquivo de cartas e devolve o baralho (lista de dicionários).
    # Formato do arquivo:
    #   1ª linha: nomes das colunas separados por ';'   (Nome;Atributo1;Atributo2;...)
    #   demais linhas: uma carta por linha             (Ferrari F40;324;478;120;1987)
    baralho = []
    try:
        with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()
    except FileNotFoundError:
        print(f'Arquivo {nome_arquivo} não encontrado!')
        return baralho

    if len(linhas) == 0:
        return baralho

    cabecalho = linhas[0].strip().split(';')
    if 'Nome' not in cabecalho:
        print(f'A primeira linha de {nome_arquivo} precisa ter a coluna "Nome"!')
        return baralho

    numero_linha = 2
    for linha in linhas[1:]:
        linha = linha.strip()
        if linha != '':
            partes = linha.split(';')
            if len(partes) != len(cabecalho):
                print(f'Linha {numero_linha} de {nome_arquivo} ignorada: número de campos incorreto.')
            else:
                carta = {}
                valida = True
                for i in range(len(cabecalho)):
                    if cabecalho[i] == 'Nome':
                        carta['Nome'] = partes[i]
                    else:
                        try:
                            carta[cabecalho[i]] = int(partes[i])    # atributos são numéricos
                        except ValueError:
                            valida = False
                if valida:
                    baralho.append(carta)
                else:
                    print(f'Linha {numero_linha} de {nome_arquivo} ignorada: atributo não numérico.')
        numero_linha += 1
    return baralho


# ---------------------------------------------------------------
# Manipulação de arquivos: ranking
# ---------------------------------------------------------------

def carregar_ranking():
    # Lê ranking.txt e devolve uma lista de listas: [nome, vitórias, partidas].
    # Se o arquivo ainda não existe, devolve uma lista vazia.
    ranking = []
    try:
        with open(ARQUIVO_RANKING, 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(';')
                if len(partes) == 3:
                    ranking.append([partes[0], int(partes[1]), int(partes[2])])
    except FileNotFoundError:
        pass
    return ranking


def salvar_ranking(ranking):
    # Escreve o ranking inteiro de volta no arquivo (uma linha por jogador).
    with open(ARQUIVO_RANKING, 'w', encoding='utf-8') as arquivo:
        for registro in ranking:
            arquivo.write(f'{registro[0]};{registro[1]};{registro[2]}\n')


def atualizar_ranking(nome, venceu):
    # Soma uma partida para o jogador e, se ele venceu, soma uma vitória.
    ranking = carregar_ranking()
    achou = False
    for registro in ranking:
        if registro[0].lower() == nome.lower():
            registro[2] += 1
            if venceu:
                registro[1] += 1
            achou = True
    if not achou:
        if venceu:
            ranking.append([nome, 1, 1])
        else:
            ranking.append([nome, 0, 1])
    salvar_ranking(ranking)


def chave_vitorias(registro):
    # Usada para ordenar o ranking pelo número de vitórias.
    return registro[1]


def mostrar_ranking():
    ranking = carregar_ranking()
    print('\n' + '=' * 60)
    print(f'{"RANKING":^60}')
    print('=' * 60)
    if len(ranking) == 0:
        print('Ainda não há partidas registradas.')
    else:
        ranking.sort(key=chave_vitorias, reverse=True)
        print(f'{"Pos.":<6}{"Jogador":<30}{"Vitórias":>10}{"Partidas":>10}')
        print('-' * 60)
        posicao = 1
        for registro in ranking:
            print(f'{posicao:<6}{registro[0]:<30}{registro[1]:>10}{registro[2]:>10}')
            posicao += 1
    print('=' * 60)


# ---------------------------------------------------------------
# Menus e configuração da partida
# ---------------------------------------------------------------

def menu_principal():
    return pedir_inteiro('''
============ SUPER TRUNFO ============
    (1) Single Player
    (2) Multiplayer
    (3) Ver Ranking
    (4) Sair
Selecione uma opção: ''', [1, 2, 3, 4])


def escolher_baralho():
    # Mostra os temas da matriz 'temas' e carrega o baralho do tema escolhido.
    # Só sai do laço quando o baralho lido tiver pelo menos 2 cartas.
    while True:
        print('\nTemas disponíveis:')
        opcoes = []
        for tema in temas:
            print(f'    ({tema[0]}) {tema[1]}')
            opcoes.append(tema[0])

        escolha = input('Selecione um tema: ').strip()
        if escolha not in opcoes:
            print('Opção inválida!')
            continue

        # A posição da opção na lista 'opcoes' é o mesmo índice da matriz 'temas':
        # se o usuário digitou "1", o índice é 0 e temas[0][2] é o nome do arquivo.
        indice = opcoes.index(escolha)
        print(f'Tema escolhido: {temas[indice][1]}')
        baralho = carregar_baralho(temas[indice][2])

        if len(baralho) < 2:
            print('Esse baralho não tem cartas suficientes! Escolha outro.')
        else:
            return baralho


def embaralhar(baralho):
    # Embaralha uma cópia do baralho e distribui as cartas, uma para cada jogador,
    # alternadamente, usando .append() nas sublistas de maos_dos_jogadores.
    copia = baralho[:]          # copia para não alterar o baralho original
    random.shuffle(copia)

    maos_dos_jogadores[0].clear()
    maos_dos_jogadores[1].clear()
    baralho_espera.clear()

    i = 0
    for carta in copia:
        maos_dos_jogadores[i % 2].append(carta)     # i%2 alterna entre 0 e 1
        i += 1


# ---------------------------------------------------------------
# Mostrar carta e escolher atributo
# ---------------------------------------------------------------

def mostrar_carta(carta, dono):
    # Exibe apenas o nome e os atributos da carta.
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


def maquina_escolher_atributo(carta, baralho):
    # A máquina escolhe o atributo em que a carta dela está mais perto do
    # maior valor do baralho inteiro. Assim, atributos com escalas diferentes
    # (ex.: 'Ano' = 2024 e 'Tanque' = 36) são comparados de forma justa.
    atributos = lista_atributos(carta)
    melhor = atributos[0]
    melhor_proporcao = -1
    for atributo in atributos:
        maximo = 0
        for outra in baralho:
            if outra[atributo] > maximo:
                maximo = outra[atributo]
        if maximo > 0:
            proporcao = carta[atributo] / maximo
        else:
            proporcao = 0
        if proporcao > melhor_proporcao:
            melhor_proporcao = proporcao
            melhor = atributo
    return melhor


# ---------------------------------------------------------------
# Uma rodada
# ---------------------------------------------------------------

def rodada(numero, vez, modo_jogo, nomes, baralho):
    # 'vez' é o índice de quem escolhe o atributo (0 = jogador 1, 1 = jogador 2).
    # As cartas da rodada são sempre as do TOPO de cada mão (posição 0).
    # cartas[0] = carta do jogador 1 | cartas[1] = carta do jogador 2
    cartas = [maos_dos_jogadores[0][0], maos_dos_jogadores[1][0]]

    print(f"\n{'*'*20} {f'RODADA {numero}':^18} {'*'*20}")
    print(f'{nomes[0]}: {len(maos_dos_jogadores[0])} cartas | '
          f'{nomes[1]}: {len(maos_dos_jogadores[1])} cartas | '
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
            atributo = maquina_escolher_atributo(cartas[1], baralho)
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
    for mao in maos_dos_jogadores:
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
        maos_dos_jogadores[vencedor].extend([cartas[vencedor], cartas[1 - vencedor]] + baralho_espera)
        baralho_espera.clear()
        vez = vencedor
        print(f'\n{"-"*40}\n| {nomes[vencedor]} venceu a rodada {numero}! |\n{"-"*40}')

    time.sleep(2)
    return vez


# ---------------------------------------------------------------
# Uma partida completa
# ---------------------------------------------------------------

def jogar_partida(modo_jogo):
    # ----- configuração -----
    if modo_jogo == 1:
        print('\nModo Singleplayer')
        nome1 = pedir_nome('Digite o seu nome: ')
        nomes = [nome1, 'Máquina']
    else:
        print('\nModo Multiplayer')
        nome1 = pedir_nome('Nome do Jogador 1: ')
        nome2 = pedir_nome('Nome do Jogador 2: ', nome1)
        nomes = [nome1, nome2]

    baralho = escolher_baralho()
    embaralhar(baralho)

    # ----- loop principal -----
    vez = 0
    numero = 1
    while len(maos_dos_jogadores[0]) > 0 and len(maos_dos_jogadores[1]) > 0:
        vez = rodada(numero, vez, modo_jogo, nomes, baralho)
        numero += 1

    # ----- finalização -----
    print('\n' + '=' * 60)
    if len(maos_dos_jogadores[0]) > 0:
        vencedor = 0
        print(f'{nomes[0]} venceu o jogo!')
    elif len(maos_dos_jogadores[1]) > 0:
        vencedor = 1
        print(f'{nomes[1]} venceu o jogo!')
    else:
        vencedor = -1
        print('O jogo terminou empatado!')
    print('=' * 60)

    # Registra no ranking (a máquina não entra no ranking).
    if modo_jogo == 1:
        atualizar_ranking(nomes[0], vencedor == 0)
    else:
        atualizar_ranking(nomes[0], vencedor == 0)
        atualizar_ranking(nomes[1], vencedor == 1)
    print('Resultado registrado no ranking.')


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------

def main():
    # Garante que o arquivo de texto de cada tema exista (cria se estiver faltando).
    i = 0
    for tema in temas:
        criar_arquivo_baralho(tema[2], baralhos_embutidos[i])
        i += 1

    while True:
        opcao = menu_principal()
        if opcao == 1 or opcao == 2:
            jogar_partida(opcao)
        elif opcao == 3:
            mostrar_ranking()
        else:
            print('Até a próxima!')
            break


main()
