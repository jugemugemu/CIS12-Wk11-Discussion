def next_tile(prev_tile:str) -> str:
    from random import choice as choose
    successor_tile = {
        'ocean': ('ocean', 'island', 'beach_l', 'cliff'),
        'lake': ('mountain', 'plains', 'plains', 'forest', 'forest'),
        'island': ('ocean',),
        'beach_l': ('plains', 'plains', 'desert', 'mountain'),
        'beach_r': ('ocean',),
        'cliff': ('mountain', 'plains', 'forest', 'ocean'),
        'mountain': ('mountain', 'forest', 'forest', 'plains', 'plains', 'desert', 'lake', 'cliff'),
        'forest': ('forest', 'mountain', 'plains', 'plains', 'lake'),
        'plains': ('mountain', 'lake', 'plains', 'forest', 'forest', 'desert'),
        'desert': ('beach_r', 'mountain', 'desert', 'plains', 'plains')
    }
    return choose(successor_tile.get(prev_tile))

def generate_terrain_1d(length:int=10):
    map = ['ocean']
    for i in range(length):
        new_tile = next_tile(map[i])
        map.append(new_tile)
    return map

def draw_map_1d(terrain_1d:list):
    bg = {
        'ocean': 44,
        'lake': 46,
        'island': 43,
        'beach_l': 43,
        'beach_r': 43,
        'cliff': 47,
        'mountain': 100,
        'forest': 42,
        'plains': 102,
        'desert': 103
    }
    map_1d = []
    for tile in terrain_1d:
        code = f"{0};{0};{bg[tile]}"
        print(f"\033[{code}m {tile} \033[0m", end="")


def generate_terrain_2d():
    return None

if __name__ == '__main__':
    #print(possible_tiles)
    #print(generate_terrain_1d(5))
    terrain_1d = generate_terrain_1d(10)
    #print(terrain_1d)
    draw_map_1d(terrain_1d)
