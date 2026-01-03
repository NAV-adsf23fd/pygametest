import pygame
import sys

# --- CẤU HÌNH ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_WIDTH = 64   # Chiều ngang hình thoi
TILE_HEIGHT = 32  # Chiều dọc hình thoi (thường bằng 1/2 chiều ngang)
MAP_SIZE = 10     # Kích thước lưới 10x10

# Màu sắc (R, G, B)
COLOR_BG = (30, 30, 30)          # Nền tối
COLOR_TILE_TOP = (100, 200, 100) # Mặt cỏ
COLOR_TILE_SIDE = (80, 160, 80)  # Cạnh bên (tối hơn để tạo khối 3D)
COLOR_HOVER = (200, 255, 200)    # Màu khi rê chuột
COLOR_SELECTED = (255, 100, 100) # Màu khi được chọn (đã click)
COLOR_OUTLINE = (255, 255, 255)  # Viền

# Offset để căn giữa bản đồ trên màn hình
OFFSET_X = SCREEN_WIDTH // 2
OFFSET_Y = 100

class IsometricGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Pygame Isometric Demo")
        self.clock = pygame.time.Clock()
        
        # Tạo dữ liệu map: False là đất bằng, True là đất được nâng cao
        self.map_data = [[False for _ in range(MAP_SIZE)] for _ in range(MAP_SIZE)]

    def cart_to_iso(self, grid_x, grid_y):
        """Chuyển tọa độ Lưới -> Màn hình (để vẽ)"""
        iso_x = (grid_x - grid_y) * (TILE_WIDTH / 2)
        iso_y = (grid_x + grid_y) * (TILE_HEIGHT / 2)
        return iso_x + OFFSET_X, iso_y + OFFSET_Y

    def iso_to_cart(self, screen_x, screen_y):
        """Chuyển tọa độ Màn hình -> Lưới (để bắt chuột)"""
        # 1. Trừ offset để về hệ toạ độ gốc (0,0) tại đỉnh trên cùng của map
        adj_x = screen_x - OFFSET_X
        adj_y = screen_y - OFFSET_Y
        
        # 2. Công thức nghịch đảo (Giải hệ phương trình từ hàm cart_to_iso)
        # grid_y = (adj_y / (TILE_HEIGHT/2) - adj_x / (TILE_WIDTH/2)) / 2
        # grid_x = (adj_y / (TILE_HEIGHT/2) + adj_x / (TILE_WIDTH/2)) / 2
        
        # Viết gọn lại:
        half_w = TILE_WIDTH / 2
        half_h = TILE_HEIGHT / 2
        
        grid_y = (adj_y / half_h - adj_x / half_w) / 2
        grid_x = (adj_y / half_h + adj_x / half_w) / 2
        
        return int(grid_x), int(grid_y)

    def draw_tile(self, x, y, is_hovered):
        """Hàm vẽ một ô gạch có độ dày giả lập 3D"""
        
        # Lấy tọa độ màn hình
        sx, sy = self.cart_to_iso(x, y)
        
        # Nếu ô này đã được click (True trong map_data), ta nâng nó lên cao 10px
        is_raised = self.map_data[x][y]
        height_offset = 15 if is_raised else 0
        
        # Áp dụng độ cao (trừ y để đi lên trên)
        sy = sy - height_offset

        # Các đỉnh của mặt trên hình thoi
        top_poly = [
            (sx, sy),                                   # Top
            (sx + TILE_WIDTH / 2, sy + TILE_HEIGHT / 2),# Right
            (sx, sy + TILE_HEIGHT),                     # Bottom
            (sx - TILE_WIDTH / 2, sy + TILE_HEIGHT / 2) # Left
        ]
        
        # Quyết định màu sắc
        if is_raised:
            color = COLOR_SELECTED
        elif is_hovered:
            color = COLOR_HOVER
        else:
            color = COLOR_TILE_TOP

        # --- VẼ KHỐI 3D (Phần thân dưới) ---
        # Chỉ vẽ phần thân nếu ô được nâng lên để tạo cảm giác độ dày
        if is_raised:
            thickness = 15
            # Đỉnh trái, đáy trái, đáy phải, đỉnh phải
            side_poly = [
                (sx - TILE_WIDTH / 2, sy + TILE_HEIGHT / 2),            # Top-Left
                (sx - TILE_WIDTH / 2, sy + TILE_HEIGHT / 2 + thickness),# Bottom-Left
                (sx + TILE_WIDTH / 2, sy + TILE_HEIGHT / 2 + thickness),# Bottom-Right
                (sx + TILE_WIDTH / 2, sy + TILE_HEIGHT / 2),            # Top-Right
                (sx, sy + TILE_HEIGHT),                                 # Center-Top (Bottom of diamond)
                (sx, sy + TILE_HEIGHT + thickness)                      # Center-Bottom
            ]
            # Vẽ 2 mặt bên (Left Face và Right Face)
            # Left Face
            pygame.draw.polygon(self.screen, COLOR_TILE_SIDE, [
                side_poly[0], side_poly[1], side_poly[5], side_poly[4]
            ])
            # Right Face
            pygame.draw.polygon(self.screen, (COLOR_TILE_SIDE[0]-20, COLOR_TILE_SIDE[1]-20, COLOR_TILE_SIDE[2]-20), [
                side_poly[4], side_poly[5], side_poly[2], side_poly[3]
            ])

        # --- VẼ MẶT TRÊN ---
        pygame.draw.polygon(self.screen, color, top_poly)
        pygame.draw.lines(self.screen, COLOR_OUTLINE, True, top_poly, 1)

    def run(self):
        while True:
            # 1. Xử lý Input
            mouse_pos = pygame.mouse.get_pos()
            hover_x, hover_y = self.iso_to_cart(mouse_pos[0], mouse_pos[1])
            
            # Kiểm tra chuột có nằm trong lưới không
            is_valid_hover = (0 <= hover_x < MAP_SIZE) and (0 <= hover_y < MAP_SIZE)

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 and is_valid_hover: # Chuột trái
                        # Đảo ngược trạng thái ô (Toggle)
                        self.map_data[hover_x][hover_y] = not self.map_data[hover_x][hover_y]

            # 2. Vẽ (Render)
            self.screen.fill(COLOR_BG)

            # Quan trọng: Vẽ theo thứ tự từ xa đến gần (Painter's Algorithm)
            for x in range(MAP_SIZE):
                for y in range(MAP_SIZE):
                    # Kiểm tra xem ô này có đang được hover không
                    is_hovered = (x == hover_x and y == hover_y)
                    self.draw_tile(x, y, is_hovered)

            # Debug text: Tọa độ Grid
            if is_valid_hover:
                font = pygame.font.SysFont('Arial', 18)
                text = font.render(f"Grid: ({hover_x}, {hover_y})", True, (255, 255, 255))
                self.screen.blit(text, (10, 10))

            pygame.display.flip()
            self.clock.tick(60)

if __name__ == "__main__":
    game = IsometricGame()
    game.run()