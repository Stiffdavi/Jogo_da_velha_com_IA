import pygame
from funcoes_jogo import verificar_vencedor, verificar_empate, mostrar_tela_final, checar_fim_de_jogo, jogada_ia


pygame.init()
WIDTH, HEIGHT = 600, 600
CELL_SIZE = WIDTH // 3
LINE_WIDTH = 5

VERMELHO = (200, 0, 0)
AZUL = (0, 0, 200)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Jogo da Velha por Davi Stefanoski")

tabela = [[None]*3 for _ in range(3)]

fps = pygame.time.Clock()
rodando = True
jogador = 'X'

while rodando:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            rodando = False  

        if jogador == 'X' and event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            coluna = x // CELL_SIZE
            linha = y // CELL_SIZE
            if tabela[linha][coluna] is None:
                tabela[linha][coluna] = jogador
                if checar_fim_de_jogo(tabela):
                    rodando = False
                else:
                    jogador = 'O'

    if rodando and jogador == 'O':
        pos = jogada_ia(tabela)
        if pos is not None:
            linha, coluna = pos
            tabela[linha][coluna] = 'O'
            if checar_fim_de_jogo(tabela):
                rodando = False
            else:
                jogador = 'X'

    screen.fill((255, 255, 255))

    line_color = (0, 0, 0)
    for i in range(1, 3):
        pygame.draw.line(screen, line_color, (CELL_SIZE * i, 0), (CELL_SIZE * i, HEIGHT), LINE_WIDTH)
        pygame.draw.line(screen, line_color, (0, CELL_SIZE * i), (WIDTH, CELL_SIZE * i), LINE_WIDTH)


    for row in range(3):
        for col in range(3):
            center_x = col * CELL_SIZE + CELL_SIZE // 2
            center_y = row * CELL_SIZE + CELL_SIZE // 2
            if tabela[row][col] == 'X':
                offset = CELL_SIZE // 4
                pygame.draw.line(screen, VERMELHO,
                                 (center_x - offset, center_y - offset),
                                 (center_x + offset, center_y + offset), LINE_WIDTH)
                pygame.draw.line(screen, VERMELHO,
                                 (center_x - offset, center_y + offset),
                                 (center_x + offset, center_y - offset), LINE_WIDTH)
            elif tabela[row][col] == 'O':
                radius = CELL_SIZE // 4
                pygame.draw.circle(screen, AZUL, (center_x, center_y), radius, LINE_WIDTH)

    fps.tick(60)
    pygame.display.update()

pygame.quit()
