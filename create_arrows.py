import pygame
import chess
import math
from config import SQUARE_SIZE

def draw_arrow(screen, start_square, end_square, color=(0, 255, 0, 128), width=16, flipped=False):
    arrow_surface = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
    if not flipped:
        start_col = chess.square_file(start_square)
        start_row = 7 - chess.square_rank(start_square)
        end_col = chess.square_file(end_square)
        end_row = 7 - chess.square_rank(end_square)
    else:
        # For a flipped board, adjust the file (x-coordinate) similar to square_to_pixel.
        start_col = 7 - chess.square_file(start_square)
        start_row = chess.square_rank(start_square)
        end_col = 7 - chess.square_file(end_square)
        end_row = chess.square_rank(end_square)
    
    start_x = start_col * SQUARE_SIZE + SQUARE_SIZE // 2
    start_y = start_row * SQUARE_SIZE + SQUARE_SIZE // 2
    end_x = end_col * SQUARE_SIZE + SQUARE_SIZE // 2
    end_y = end_row * SQUARE_SIZE + SQUARE_SIZE // 2

    base_factor = math.cos(math.pi / 6)
    def get_arrow_head_size(distance):
        return 30 if distance >= 30 else distance / 2
    def compute_shaft_end(end_x, end_y, angle, arrow_head_size):
        shaft_offset = arrow_head_size * base_factor
        delta = min(2, shaft_offset)
        adjusted_offset = shaft_offset - delta
        shaft_end_x = end_x - adjusted_offset * math.cos(angle)
        shaft_end_y = end_y - adjusted_offset * math.sin(angle)
        return shaft_end_x, shaft_end_y

    # Special case: Knight move arrow drawing.
    if ((abs(end_col - start_col) == 2 and abs(end_row - start_row) == 1) or 
        (abs(end_col - start_col) == 1 and abs(end_row - start_row) == 2)):
        if abs(end_col - start_col) > abs(end_row - start_row):
            mid_x, mid_y = end_x, start_y
        else:
            mid_x, mid_y = start_x, end_y
        pygame.draw.line(arrow_surface, color, (start_x, start_y), (mid_x, mid_y), width)
        small_square_size = int(width * 0.85)
        square_rect = pygame.Rect(
            int(mid_x - small_square_size / 2),
            int(mid_y - small_square_size / 2),
            small_square_size,
            small_square_size
        )
        pygame.draw.rect(arrow_surface, color, square_rect)

        dx = end_x - mid_x
        dy = end_y - mid_y
        distance = math.hypot(dx, dy)
        if distance == 0:
            return
        angle = math.atan2(dy, dx)
        arrow_head_size = get_arrow_head_size(distance)
        shaft_end = compute_shaft_end(end_x, end_y, angle, arrow_head_size)
        pygame.draw.line(arrow_surface, color, (mid_x, mid_y), shaft_end, width)
        left_x = end_x - arrow_head_size * math.cos(angle - math.pi / 6)
        left_y = end_y - arrow_head_size * math.sin(angle - math.pi / 6)
        right_x = end_x - arrow_head_size * math.cos(angle + math.pi / 6)
        right_y = end_y - arrow_head_size * math.sin(angle + math.pi / 6)
        pygame.draw.polygon(arrow_surface, color, [(end_x, end_y), (left_x, left_y), (right_x, right_y)])
    else:
        dx = end_x - start_x
        dy = end_y - start_y
        distance = math.hypot(dx, dy)
        if distance == 0:
            return
        angle = math.atan2(dy, dx)
        arrow_head_size = get_arrow_head_size(distance)
        shaft_end = compute_shaft_end(end_x, end_y, angle, arrow_head_size)
        pygame.draw.line(arrow_surface, color, (start_x, start_y), shaft_end, width)
        
        left_x = end_x - arrow_head_size * math.cos(angle - math.pi / 6)
        left_y = end_y - arrow_head_size * math.sin(angle - math.pi / 6)
        right_x = end_x - arrow_head_size * math.cos(angle + math.pi / 6)
        right_y = end_y - arrow_head_size * math.sin(angle + math.pi / 6)
        pygame.draw.polygon(arrow_surface, color, [(end_x, end_y), (left_x, left_y), (right_x, right_y)])
    
    screen.blit(arrow_surface, (0, 0))


def draw_arrows(screen, arrows, flipped=False):
    for start_sq, end_sq in arrows:
        draw_arrow(screen, start_sq, end_sq, flipped=flipped)
