import pygame as pg
import sys
import os


def finder(arr, img, x, y):
    pos = [[x, y]]
    arr[x][y] = 1
    maxx, maxy, minx, miny = x, y, x, y
    while pos:
        curr = pos.pop(0)
        for offset in [[-1, 0], [0, 1], [1, 0], [0, -1]]:
            new_pos = [curr[0]+offset[0], curr[1]+offset[1]]
            if 0 <= new_pos[0] < img.get_width() \
                    and 0 <= new_pos[1] < img.get_height() \
                    and not arr[new_pos[0]][new_pos[1]] \
                    and img.get_at((0, 0)) != img.get_at(new_pos) \
                    and new_pos not in pos:
                minx = min(minx, new_pos[0])
                miny = min(miny, new_pos[1])
                maxx = max(maxx, new_pos[0])
                maxy = max(maxy, new_pos[1])
                pos.append(new_pos)
                arr[new_pos[0]][new_pos[1]] = 1
    return minx, miny, maxx - minx + 1, maxy - miny + 1


def main():
    path = ''
    if getattr(sys, 'frozen', False):
        path = os.path.dirname(sys.executable)
    elif __file__:
        path = os.path.dirname(__file__)
    inp_path = path+"\\input\\"
    if not os.path.isdir(inp_path):
        os.mkdir(inp_path)
        return

    out_path = path+"\\output\\"
    if not os.path.isdir(out_path):
        os.mkdir(out_path)

    for file in os.listdir(inp_path):
        filename = os.fsdecode(file)
        img = pg.image.load(f"input/{filename}")
        width, height = img.get_width(), img.get_height()
        arr = [[0 for _ in range(height)] for _ in range(width)]
        i, c = 0, 0
        while i < width*height:
            if arr[i % width][i // width] != 0:
                i += 1
                continue
            if img.get_at((0, 0)) != img.get_at((i % width, i // width)):
                c += 1
                print(c)
                pos = finder(arr, img, i % width, i // width)
                new_img = img.subsurface(pg.Rect(*pos))
                name = filename[:filename.rfind('.')]+f"-{c}"+filename[filename.rfind('.'):]
                pg.image.save(new_img, out_path+name)
            i += 1


if __name__ == '__main__':
    main()
