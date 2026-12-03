
import msvcrt
import os
import random

counter = 0

def title():
        print(  '██▀██▀██ ▀██▀ ███▄██ ██▀██ ██▀██ ██ ▄▄ ██ ██▀██ ██▀██ ██▀██ ██▀██ ██▀██\n'     
                '██ ██ ██  ██  ██ ▀██ ██▄   ██▄▄▄ ██ ██ ██ ██▄   ██▄   ██▄█▀ ██▄   ██▄█▀\n'     
                '█▓░█▓░█▓  █▓░ █▓░ █▓ █▓░▄▄ ▄▄ █▓ █▓░█▓░█▓ █▓░▄▄ █▓░▄▄ █▓░   █▓░▄▄ █▓░█▓\n'    
                '▀▀    ▀▀ ▀▀▀▀ ▀▀  ▀▀ ▀▀▀▀▀ ▀▀▀▀▀ ▀▀▀▀▀▀▀▀ ▀▀▀▀▀ ▀▀▀▀▀ ▀▀    ▀▀▀▀▀ ▀▀ ▀▀'
                '\n\n\n') #Blunder text

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def get_setup_inputs(alma):
    alma = 0
    while alma == 0:
        try:
            width = int(input('Kérem a pálya szélességét(5-15): '))
            if 5 <= width <= 15:
                alma += 1       
        except ValueError:
                print('Számot adj meg.')

    while alma == 1:
        try:
            height = int(input('Kérem a pálya magasságát(5-15): '))
            if 5 <= height <= 15:
                alma += 1
        except ValueError:
            print('Számot adj meg.')

    max_mines = (width * height) - 1
    while alma == 2:
        try:
            mines = int(input(f'Add meg a bányák számát (1-{max_mines}): '))
            if 1 <= mines <= max_mines:
                print(f'Adj meg egy számot 1 és {max_mines}.')
                alma += 1
        except ValueError:
            print('Számot adj meg.')

    return width, height, mines


def create_board(width, height, num_mines):
    # Initialize empty grids
    mines = [[False for _ in range(width)] for _ in range(height)]
    counts = [[0 for _ in range(width)] for _ in range(height)]

    # Place mines randomly
    positions = [(r, c) for r in range(height) for c in range(width)]
    mine_positions = random.sample(positions, num_mines)
    for r, c in mine_positions:
        mines[r][c] = True

    # Calculate adjacent mine numbers
    for r in range(height):
        for c in range(width):
#            if mines[r][c]:
#                return True
            count = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < height and 0 <= nc < width and mines[nr][nc]:
                        count += 1
            counts[r][c] = count

    return mines, counts


def flood_fill(r, c, width, height, revealed, flagged, mines, counts):
    if not (0 <= r < height and 0 <= c < width):
        return
    if revealed[r][c] or flagged[r][c] or mines[r][c]:
        return

    revealed[r][c] = True

    # If the tile has 0 adjacent mines, recursively reveal surrounding tiles
    if counts[r][c] == 0:
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                if dr != 0 or dc != 0:
                    flood_fill(
                        r + dr,
                        c + dc,
                        width,
                        height,
                        revealed,
                        flagged,
                        mines,
                        counts,
                    )


def render(
    width,
    height,
    cursor_r,
    cursor_c,
    revealed,
    flagged,
    mines,
    counts,
    num_mines,
    game_over=False,
    won=False,
):
        
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    BOLD = "\033[1m"
    RESET = "\033[0m"
    
    clear_screen()
    flags_placed = sum(row.count(True) for row in flagged)
    title()
    print(f'MINESWEEPER | {RED}Aknák: {num_mines}{RESET} | {GREEN}Zászlók: {flags_placed}{RESET}')
    print(f'Billentyűk: {BLUE}[W/A/S/D]{RESET} Mozog | {YELLOW}[E]{RESET} Felfedez | {GREEN}[F]{RESET} Zászló | [Q] Kilép\n')
 
    for r in range(height):
        row_str = []
        for c in range(width):
            # Determine the character for the cell
            if game_over and mines[r][c]:
                char = (f'{RED}*{RESET}')
            elif revealed[r][c]:
                char = ' ' if counts[r][c] == 0 else str(counts[r][c])
            elif flagged[r][c]:
                char = (f'{GREEN}F{RESET}')
            else:
                char = '.'

            # Highlight cursor position with brackets
            if r == cursor_r and c == cursor_c and not game_over:
                row_str.append(f'[{char}]')
            else:
                row_str.append(f' {char} ')
        print(''.join(row_str))

    print()
    if game_over:
        if won:
            print('Nyertél! Minden aknát megtaláltál!')
        else:
            print('BOOM! Felrobbantottál egy aknát, játék vége!')


def main(alma):
    clear_screen()
    width, height, num_mines = get_setup_inputs(alma)
    mines, counts = create_board(width, height, num_mines)

    revealed = [[False for _ in range(width)] for _ in range(height)]
    flagged = [[False for _ in range(width)] for _ in range(height)]

    cursor_r, cursor_c = 0, 0
    total_safe_tiles = (width * height) - num_mines

    while True:
        render(
            width,
            height,
            cursor_r,
            cursor_c,
            revealed,
            flagged,
            mines,
            counts,
            num_mines,
        )

        # Read single keypress using msvcrt
        key = msvcrt.getch().decode('utf-8', errors='ignore').lower()

        if key == 'q':
            print('Kilépés...')
            return
        elif key == 'w' and cursor_r > 0:
            cursor_r -= 1
        elif key == 's' and cursor_r < height - 1:
            cursor_r += 1
        elif key == 'a' and cursor_c > 0:
            cursor_c -= 1
        elif key == 'd' and cursor_c < width - 1:
            cursor_c += 1
        elif key == 'f':
            if not revealed[cursor_r][cursor_c]:
                flagged[cursor_r][cursor_c] = not flagged[cursor_r][cursor_c]
        elif key == 'e':
            if flagged[cursor_r][cursor_c] or revealed[cursor_r][cursor_c]:
                return True

            if mines[cursor_r][cursor_c]:
                render(
                    width,
                    height,
                    cursor_r,
                    cursor_c,
                    revealed,
                    flagged,
                    mines,
                    counts,
                    num_mines,
                    game_over=True,
                    won=False,
                )
                return
            else:
                flood_fill(
                    cursor_r,
                    cursor_c,
                    width,
                    height,
                    revealed,
                    flagged,
                    mines,
                    counts,
                )

                # Check win condition
                revealed_count = sum(row.count(True) for row in revealed)
                if revealed_count == total_safe_tiles:
                    render(
                        width,
                        height,
                        cursor_r,
                        cursor_c,
                        revealed,
                        flagged,
                        mines,
                        counts,
                        num_mines,
                        game_over=True,
                        won=True,
                    )
                    return


if __name__ == '__main__':
    main(counter)
