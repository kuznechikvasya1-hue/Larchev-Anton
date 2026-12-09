import tkinter as tk
import math

# --- Configuration ---
WIDTH, HEIGHT = 1920, 1440
FOV = math.radians(60)  # 60 degrees Field of View
NUM_RAYS = WIDTH        # One ray per vertical column
MAX_DEPTH = 20          # Max render distance

# 2D Map (1 = Wall, 0 = Empty)
MAP = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 1, 1],
    [1, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 1, 0, 1],
    [1, 0, 1, 0, 1, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
]
MAP_H = len(MAP)
MAP_W = len(MAP[0])

# Player State
player = {'x': 1.5, 'y': 1.5, 'angle': 0.0, 'speed': 0.05, 'rot_speed': 0.05}
keys = {'w': False, 'a': False, 's': False, 'd': False, 'left': False, 'right': False}

# --- Core Functions ---

def cast_ray(px, py, ray_angle):
    """DDA Algorithm to find wall intersection"""
    ray_dir_x = math.cos(ray_angle)
    ray_dir_y = math.sin(ray_angle)
    
    map_x = int(px)
    map_y = int(py)
    
    # Length of ray from one x/y-side to next x/y-side
    delta_dist_x = abs(1 / ray_dir_x) if ray_dir_x != 0 else 1e30
    delta_dist_y = abs(1 / ray_dir_y) if ray_dir_y != 0 else 1e30
    
    # Calculate step and initial side_dist
    if ray_dir_x < 0: step_x, side_dist_x = -1, (px - map_x) * delta_dist_x
    else:             step_x, side_dist_x =  1, (map_x + 1.0 - px) * delta_dist_x
        
    if ray_dir_y < 0: step_y, side_dist_y = -1, (py - map_y) * delta_dist_y
    else:             step_y, side_dist_y =  1, (map_y + 1.0 - py) * delta_dist_y

    # DDA Loop
    hit = 0
    side = 0
    while hit == 0:
        if side_dist_x < side_dist_y:
            side_dist_x += delta_dist_x
            map_x += step_x
            side = 0
        else:
            side_dist_y += delta_dist_y
            map_y += step_y
            side = 1
            
        if map_x < 0 or map_x >= MAP_W or map_y < 0 or map_y >= MAP_H:
            break
        if MAP[map_y][map_x] > 0:
            hit = 1

    # Calculate perpendicular wall distance (prevents fisheye)
    if side == 0: perp_wall_dist = (side_dist_x - delta_dist_x)
    else:         perp_wall_dist = (side_dist_y - delta_dist_y)
    
    return perp_wall_dist, side

def update_player():
    """Handles movement and collision detection"""
    move_x, move_y = 0, 0
    
    if keys['w']:
        move_x += math.cos(player['angle']) * player['speed']
        move_y += math.sin(player['angle']) * player['speed']
    if keys['s']:
        move_x -= math.cos(player['angle']) * player['speed']
        move_y -= math.sin(player['angle']) * player['speed']
        
    # Strafe
    if keys['a']:
        move_x += math.cos(player['angle'] - math.pi/2) * player['speed']
        move_y += math.sin(player['angle'] - math.pi/2) * player['speed']
    if keys['d']:
        move_x += math.cos(player['angle'] + math.pi/2) * player['speed']
        move_y += math.sin(player['angle'] + math.pi/2) * player['speed']

    # Simple collision detection
    if MAP[int(player['y'])][int(player['x'] + move_x)] == 0: player['x'] += move_x
    if MAP[int(player['y'] + move_y)][int(player['x'])] == 0: player['y'] += move_y

    if keys['left']:  player['angle'] -= player['rot_speed']
    if keys['right']: player['angle'] += player['rot_speed']

def render_frame(canvas):
    """Draws the 3D perspective"""
    canvas.delete("all")
    
    # Draw Ceiling and Floor
    canvas.create_rectangle(0, 0, WIDTH, HEIGHT//2, fill="#333333", outline="")
    canvas.create_rectangle(0, HEIGHT//2, WIDTH, HEIGHT, fill="#555555", outline="")
    
    # Cast rays and draw walls
    for x in range(NUM_RAYS):
        # Calculate ray angle across the FOV
        ray_angle = (player['angle'] - FOV/2) + (x / NUM_RAYS) * FOV
        
        dist, side = cast_ray(player['x'], player['y'], ray_angle)
        
        # Correct fisheye effect
        dist *= math.cos(ray_angle - player['angle'])
        
        # Calculate height of line to draw on screen
        line_height = int(HEIGHT / dist) if dist > 0 else HEIGHT
        
        draw_start = max(0, int(-line_height/2 + HEIGHT/2))
        draw_end = min(HEIGHT, int(line_height/2 + HEIGHT/2))
        
        # Color based on distance and side (shading)
        shade = int(255 / (1 + dist * dist * 0.1)) # Simple distance shading
        if side == 1: shade = int(shade * 0.7)    # Darker for Y-side walls
        
        color = f'#{shade:02x}{shade:02x}{shade:02x}'
        
        # Draw the vertical strip
        canvas.create_line(x, draw_start, x, draw_end, fill=color, width=1)

def handle_input(event, pressed):
    """Maps keyboard events to state"""
    key = event.keysym
    if key == 'w': keys['w'] = pressed
    elif key == 's': keys['s'] = pressed
    elif key == 'a': keys['a'] = pressed
    elif key == 'd': keys['d'] = pressed
    elif key == 'Left': keys['left'] = pressed
    elif key == 'Right': keys['right'] = pressed

def game_loop(root, canvas):
    """The main game loop"""
    update_player()
    render_frame(canvas)
    root.after(16, game_loop, root, canvas) # ~60 FPS

# --- Setup Tkinter ---
root = tk.Tk()
root.title("Tkinter Raycaster")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black", highlightthickness=0)
canvas.pack()

# Bind inputs
root.bind('<KeyPress>', lambda e: handle_input(e, True))
root.bind('<KeyRelease>', lambda e: handle_input(e, False))

# Start loop
game_loop(root, canvas)
root.mainloop()