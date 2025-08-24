import pygame
WIDTH, HEIGHT = 600, 600
CELL_SIZE = WIDTH // 3
LINE_WIDTH = 5

VERMELHO = (200, 0, 0)
AZUL = (0, 0, 200)

screen = pygame.display.set_mode((WIDTH, HEIGHT))

def verificar_vencedor(tabela):
    for row in tabela:
        if row[0] == row[1] == row[2] and row[0] is not None:
            return row[0]

    for col in range(3):
        if tabela[0][col] == tabela[1][col] == tabela[2][col] and tabela[0][col] is not None:
            return tabela[0][col]

    if tabela[0][0] == tabela[1][1] == tabela[2][2] and tabela[0][0] is not None:
        return tabela[0][0]
    if tabela[0][2] == tabela[1][1] == tabela[2][0] and tabela[0][2] is not None:
        return tabela[0][2]
    return None

def verificar_empate(tabela):
    return all(cell is not None for row in tabela for cell in row) and verificar_vencedor(tabela) is None

def mostrar_tela_final(mensagem):
    screen.fill((255, 255, 255))  
    fonte = pygame.font.Font(None, 72)  
    texto = fonte.render(mensagem, True, (0, 0, 0)) 
    rect_texto = texto.get_rect(center=(WIDTH//2, HEIGHT//2))
    screen.blit(texto, rect_texto)
    pygame.display.update()

    esperando = True
    while esperando:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or event.type == pygame.KEYDOWN:
                esperando = False

def checar_fim_de_jogo(tabela):
    vencedor = verificar_vencedor(tabela)
    if vencedor:
        mostrar_tela_final(f"JOGADOR '{vencedor}' GANHOU")
        return True
    if verificar_empate(tabela):
        mostrar_tela_final("DEU VELHA!")
        return True
    return False

def get_celulas_vazias(tabela):
    return [(r, c) for r in range(3) for c in range(3) if tabela[r][c] is None]

def minimax(tabela, movimento, ia_jogando):
    vencedor = verificar_vencedor(tabela)
    if vencedor == "X": return -1
    if vencedor == "O": return 1
    if verificar_empate(tabela): return 0

    if ia_jogando:
        melhor_valor = -float('inf') 
        for linha, col in get_celulas_vazias(tabela):
            tabela[linha][col] = 'O' 
            valor = minimax(tabela, movimento+1, False)
            melhor_valor = max(melhor_valor, valor)
            tabela[linha][col] = None  
        return melhor_valor
    else:
        melhor_valor = float('inf')  
        for linha, col in get_celulas_vazias(tabela):
            tabela[linha][col] = 'X'  
            valor = minimax(tabela, movimento+1, True)
            melhor_valor = min(melhor_valor, valor)
            tabela[linha][col] = None
        return melhor_valor

def jogada_ia(tabela):
    melhor_valor = -float('inf')
    melhor_posicao = None

    for linha, col in get_celulas_vazias(tabela):
        tabela[linha][col] = 'O'
        valor = minimax(tabela, 0, False)
        tabela[linha][col] = None

        if valor > melhor_valor:
            melhor_valor = valor
            melhor_posicao = (linha, col)

    return melhor_posicao