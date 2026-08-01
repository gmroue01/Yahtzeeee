import pygame
from game_logic import get_roll_dice
from constants import *


def draw_dice(rolL_dice: list[int], font: pygame.font):
    dice_rects = get_dice_rects()
    for i, rect in enumerate(dice_rects):
        color = (255, 215, 0) if kept_dice[i] == 1 else (255, 255, 255)
        pygame.draw.rect(screen, color, rect, 2)
        die = font.render(str(roll_dice[i]), True, (255, 255, 255))
        die_rect = die.get_rect(center=rect.center)
        screen.blit(die, die_rect)


def draw_title(font: pygame.font):

    title = font.render(GAME_TITLE, True, (255, 255, 255))
    title_rect = title.get_rect(midtop=(X_TITLE, Y_TITLE))
    screen.blit(title, title_rect)


def get_dice_rects():
    """
    Return all the dice rectangle position.

    Args : 
        None
    Returns:

        rects (list[pygame.Rect()]) : a list of the pygame Rect object.


    """

    rects = []

    for i in range(NUM_DICE):
        rect = pygame.Rect(X_START_DICE + i * (DICE_SIZE + DICE_SPACING),
                           Y_START_DICE, DICE_SIZE, DICE_SIZE)
        rects.append(rect)
    return rects


pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
screen.fill(COLOR_BACKGROUND)
font_title = pygame.font.Font(None, 60)
font_dice = pygame.font.Font(None, 36)
max_round = 3

running = True


# gameplay variables
roll_dice = [0]*5
kept_dice = [0]*5


while running:
    for round_num in range(1, max_round + 2):
        screen.fill(COLOR_BACKGROUND)

        draw_title(font_title)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    roll_dice = get_roll_dice(roll_dice, kept_dice)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                dice_rects = get_dice_rects()
                for i, rect in enumerate(dice_rects):
                    if rect.collidepoint(event.pos):
                        kept_dice[i] = 1 - kept_dice[i]

        draw_dice(roll_dice, font_dice)
        pygame.display.flip()


pygame.quit()
