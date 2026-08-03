import pygame
from game_logic import get_roll_dice
from constants import *
from figure import get_valid_figures
from score import get_value_occurence, update_score


def draw_dice(rolL_dice: list[int], font: pygame.font):
    # Single source of truth for the position/size of the 5 dice:
    # each `rect` is used both to draw the square AND to center the text inside it.
    dice_rects = get_dice_rects()

    for i, rect in enumerate(dice_rects):
        # Outline color based on the die's "kept" state (visual feedback)
        color = (255, 215, 0) if kept_dice[i] == 1 else (255, 255, 255)

        # 1. Draw the square itself, using `rect` directly
        #    (position AND size are already in this object)
        pygame.draw.rect(screen, color, rect, 2)

        # 2. Create the text (just the digit's image, not positioned yet)
        die = font.render(str(roll_dice[i]), True, (255, 255, 255))

        # 3. Position that text to be centered INSIDE this same `rect`
        #    -> `rect.center` guarantees the text and square stay aligned
        die_rect = die.get_rect(center=rect.center)

        # 4. Blit the positioned text onto the screen
        screen.blit(die, die_rect)


def draw_title(font: pygame.font):

    title = font.render(GAME_TITLE, True, (255, 255, 255))
    title_rect = title.get_rect(midtop=(X_TITLE, Y_TITLE))
    screen.blit(title, title_rect)


def draw_rolls_left(rolls_left: int, font: pygame.font):
    roll_left = font.render(
        f"{rolls_left}/{MAX_ROLLS} roll", True, (255, 255, 255))
    roll_left_rect = roll_left.get_rect(topleft=(X_ROLLS_LEFT, Y_ROLLS_LEFT))
    screen.blit(roll_left, roll_left_rect)


def get_submit_figure_btn():
    return pygame.Rect(X_SUBMIT_FIGURE, Y_SUBMIT_FIGURE, SUBMIT_FIGURE_WIDTH, SUBMIT_FIGURE_HEIGHT)


def draw_submit_figure_btn(font: pygame.font):
    btn_rect = get_submit_figure_btn()

    pygame.draw.rect(screen, (70, 70, 70), btn_rect)

    text = font.render("Submit the figure", True, (255, 255, 255))
    text_rect = text.get_rect(center=btn_rect.center)
    screen.blit(text, text_rect)


def get_figure_rects():
    """
        This function creates the rectangle where each figure name will be display.

    Args : None

    Returns :
        figures (list[pygame.Rect]) : list of the pygame.Rect object that are rectangle.

    """

    figures = []

    for i in range(NUM_FIGURES):
        row = i // NUM_COLS
        col = i % NUM_COLS

        x_figure = X_START_FIGURE + col * \
            (FIGURE_SIZE_WIDTH + FIGURE_COL_SPACING)
        y_figure = Y_START_FIGURE + row * \
            (FIGURE_SIZE_HEIGHT + FIGURE_ROW_SPACING)
        fig = pygame.Rect(x_figure, y_figure,
                          FIGURE_SIZE_WIDTH, FIGURE_SIZE_HEIGHT)
        figures.append(fig)
    return figures


def draw_figure(user_grid: dict, font: pygame.font, selected_figure: str):
    fig = get_figure_rects()
    for i, rect in enumerate(fig):

        # colored in red if the figure has already been used.

        if (user_grid[FIGURES[i]] == True):
            color = (255, 0, 0)
        elif (selected_figure == FIGURES[i]):
            color = (0, 255, 0)
        else:
            color = (255, 255, 255)

        pygame.draw.rect(screen, color, rect, 5)

        f = font.render(str(FIGURES[i]), True, (255, 255, 255))
        f_rect = f.get_rect(center=rect.center)

        screen.blit(f, f_rect)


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


def get_show_grid_btn():
    return pygame.Rect(X_SHOW_GRID_BTN, Y_SHOW_GRID_BTN, SHOW_GRID_BTN_SIZE, SHOW_GRID_BTN_SIZE)


def draw_show_grid_btn(font: pygame.font):
    show_grid_btn = get_show_grid_btn()
    pygame.draw.rect(screen, (0, 255, 0), show_grid_btn, 3)
    grid = font.render("Show the grid", True, (255, 255, 255))
    grid_rect = grid.get_rect(center=show_grid_btn.center)
    screen.blit(grid, grid_rect)


def get_figure_cols():

    rects = []
    for i in range(NUM_FIGURES):
        rect = pygame.Rect(
            X_START_GRID,
            Y_START_GRID + i * (GRID_SPACING + GRID_LINE_HEIGHT),
            GRID_LINE_WIDTH,
            GRID_LINE_HEIGHT,
        )
        rects.append(rect)
    return rects


def get_player_cols(player_index: int):

    x = X_START_GRID + GRID_LINE_WIDTH * (player_index + 1)
    rects = []
    for i in range(NUM_FIGURES):
        rect = pygame.Rect(
            x,
            Y_START_GRID + i * (GRID_SPACING + GRID_LINE_HEIGHT),
            GRID_LINE_WIDTH,
            GRID_LINE_HEIGHT,
        )
        rects.append(rect)
    return rects


def draw_yahtzee_grid(user_grid: dict, font: pygame.font.Font):
    """Grille a 2 colonnes : nom de la figure + son etat (deja jouee ou non)."""
    figure_cols = get_figure_cols()
    # une seule colonne : pas de multi-joueur ici
    score_col = get_player_cols(0)

    # --- Colonne des figures ---
    for i, cell in enumerate(figure_cols):
        pygame.draw.rect(screen, (255, 255, 255), cell, 1)
        label = font.render(
            f"{FIGURES[i]}({FIGURES_SCORE[i]})", True, (255, 255, 255))
        label_score = font.render(
            f"({FIGURES_SCORE[i]})", True, (255, 255, 255))

        screen.blit(label, label.get_rect(
            center=(cell.centerx, cell.centery - 10)))
        screen.blit(label_score, label_score.get_rect(
            center=(cell.centerx, cell.centery + 10)))

    # --- Colonne unique : etat de la figure ---
    for i, cell in enumerate(score_col):
        pygame.draw.rect(screen, (255, 255, 255), cell, 1)
        used = user_grid[FIGURES[i]]
        text = "X" if used else "-"
        r = font.render(text, True, (255, 255, 255))
        screen.blit(r, r.get_rect(center=cell.center))


pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
screen.fill(COLOR_BACKGROUND)
font_title = pygame.font.Font(None, 60)
font_dice = pygame.font.Font(None, 36)
font_submit_figure = pygame.font.Font(None, 25)
font_figure = pygame.font.Font(None, 20)
font_grid = pygame.font.Font(None, 15)
font_show_grid_btn = pygame.font.Font(None, 25)
running = True
show_grid = False


# gameplay variables
roll_dice = [0]*5
kept_dice = [0]*5
rolls_left = 4
current_turn = 0
user_grid = {"aces": False, "twos": False, "threes": False, "fours": False, "fives": False, "sixes": False, "3 of a kind": False,
             "4 of a kind": False, "full house": False, "small straight": False, "large straight": False, "yathzee": False, "chance": False}


user_score = 0
selected_figure = None
figure_chosen = None
while running and current_turn < 13:

    screen.fill(COLOR_BACKGROUND)
    draw_title(font_title)
    draw_rolls_left(rolls_left, font_title)
    draw_submit_figure_btn(font_submit_figure)
    draw_figure(user_grid, font_figure, selected_figure)
    draw_show_grid_btn(font_show_grid_btn)
    draw_dice(roll_dice, font_dice)

    if show_grid:
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.fill(COLOR_BACKGROUND)
        screen.blit(overlay, (0, 0))
        draw_yahtzee_grid(user_grid, font_grid)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                roll_dice = get_roll_dice(roll_dice, kept_dice)

                value_occurrence = get_value_occurence(roll_dice)
                valid_figure_dict = get_valid_figures(
                    roll_dice, value_occurrence)

                rolls_left -= 1

        elif event.type == pygame.MOUSEBUTTONDOWN:

            if get_show_grid_btn().collidepoint(event.pos):
                show_grid = True

            dice_rects = get_dice_rects()
            for i, rect in enumerate(dice_rects):
                if rect.collidepoint(event.pos):
                    kept_dice[i] = 1 - kept_dice[i]

            figures_rect = get_figure_rects()
            for i, fig in enumerate(figures_rect):
                if fig.collidepoint(event.pos):
                    figure_chosen = FIGURES[i]
                    selected_figure = figure_chosen

                    # if figure_selected == False and user_grid == False, then figure_selected = True
                    if (user_grid[figure_chosen] == False):
                        selected_figure = figure_chosen
                    else:
                        selected_figure = None

            submit_figure_rect = get_submit_figure_btn()
            if submit_figure_rect.collidepoint(event.pos):
                if (valid_figure_dict[figure_chosen] == False and MAX_ROLLS != rolls_left):
                    print("error")
                else:
                    user_score, user_grid = update_score(
                        figure_chosen, user_score, roll_dice, user_grid)
                    rolls_left = 3
                    print(user_score)
        elif event.type == pygame.MOUSEBUTTONUP:
            show_grid = False

    pygame.display.flip()


pygame.quit()
