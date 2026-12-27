"""Details inferred from Panyu campus footage. Horizontal units are plan pixels."""


def library(box, tree):
    # Recessed dark window strips behind paired fins, looking towards the lake.
    for floor in range(7):
        z = .3 + floor*4.2
        box('LibraryGlass', '364958', 0, -63.91, 83.5, .14, z, 3.67)
        for j in range(-13, 14):
            box('LibraryMullion', '908b80', j*3, -63.81, .064, .09, z, 3.67)
    for j in range(-14, 15):
        x = j*3
        if j % 2 == 0:
            box('LibraryFin', 'e8d5b7', x, -63.57, .59, .94, .2, 29.8)
        else:
            for dx in (-.42, .42):
                box('LibraryScreen', 'd8b995', x+dx, -63.64, .15, .78, 4.32, 25.65)
    for z in (4.17, 29.55):
        box('LibraryCornice', 'f1dfc0', 0, -63.47, 84.7, 1.16, z, .46)
    box('LibraryPlaque', 'f1dfc0', 33, -62.91, 2.61, .21, 18.21, 9.3)
    box('LibraryRoof', '8d8c82', 0, -73.5, 83.2, 18.2, 30, .15)
    box('LibraryLantern', '4a5156', 0, -75, 10, 6, 30.15, 2.4)
    box('LibraryEntry', '243847', 0, -63.29, 11.3, .41, .21, 3.87)
    box('LibraryCanopy', 'c8ad8d', 0, -61.87, 13, 3.5, 3.96, .38)
    for x in (-5, -2, 2, 5):
        box('EntranceColumn', 'cfbda6', x, -60.6, .3, .3, .2, 3.76)
    for s in (-1, 1):
        x = s*25
        box('ReadingRoom', '304752', x, -54.5, 26, 19, .2, 3.81)
        for j in range(-6, 7):
            box('TerracePost', '9b9589', x+2*j, -44.94, .09, .14, .2, 5.37)
        box('Terrace', 'dbc5a6', x, -54.5, 26.6, 19.4, 4.01, .6)
        box('TerraceRail', '5a5d54', x, -44.94, 26, .09, 5.51, .1)
        for side in (-1, 1):
            box('TerraceEdge', 'cfbda6', x+side*13, -54.5, .36, 19, 4.61, .82)
        for j in range(22):
            # A broad staircase flanks the lower central entrance.
            box('LibrarySteps', 'dcd5c6', s*10, -50.4-j*.315, 4, .315,
                .205, (4.61-.205)*(j+1)/22)
        box('StairLanding', 'dcd5c6', s*10, -60.65, 4, 6.7, .205, 4.405)
        for j in range(-2, 3):
            box('RoofPlanter', '507149', x+j*4, -48, 3.4, 1, 4.61, .72)
            tree(x+j*4, -41, 6.3+(j%2))


def residence(item, box, f, w, d):
    """T6/T7: keep the original wall datum and open up the ground floor."""
    name = item['name']
    h = item['height']
    storeys = round(h/3.72)
    step = h/storeys
    bays = round(w/2.65)
    pitch = (w-1)/bays
    item.update(color='e6cda8', z=step, height=h-step)
    box(name+'Core', '705046', 0, 0, w*.38, d*.71, 0, step, f)
    for s in (-1, 1):
        front = s*d/2
        box(name+'Podium', '765346', 0, front, w, .19, step, step*2, f)
        for j in range(bays+1):
            x = (j-bays/2)*pitch
            box(name+'Column', '704e44', x, front+s*.18, .39, .72, 0, step*3, f)
            box(name+'Fin', 'f1debc', x, front+s*.21, .28, .85, step*3, h-3*step, f)
            if j%2 == 0:
                box(name+'CrownPost', 'b49472', x, front, .42, .48, h, 1.78, f)
        for j in range(bays):
            x = (j+.5-bays/2)*pitch
            box(name+'Mullion', '847b6d', x-.35, front+s*.23, .085, .1, step, h-step, f)
            box(name+'Trim', 'c0af93', x+.33, front+s*.24, .085, .11, step, h-step, f)
        for k in range(1, storeys):
            z = k*step
            box(name+'Glass', '324550', 0, front+s*.15, w-.8, .1, z+.2, step-.46, f)
            box(name+'Balcony', '94705d', 0, front+s*.45, w-.65, .91, z, .23, f)
            box(name+'Rail', '987865', 0, front+s*.84, w-.8, .08, z+.23, .84, f)
            box(name+'Handrail', '5b4d48', 0, front+s*.84, w-.8, .08, z+1.22, .09, f)
            box(name+'Lintel', '8f8374', 0, front+s*.23, w-.8, .08, z+2.86, .1, f)
            for j in range(bays):
                x = (j+.5-bays/2)*pitch + .69
                box(name+'AC', 'cac4b9', x, front+s*.43, .56, .42, z+1.31, .59, f)
    box(name+'Roof', '966b54', 0, 0, w+.82, d+.81, h+1.78, .48, f)


def campus_wings(box):
    # The outside galleries connect each pair of teaching blocks across a courtyard.
    for side in (-1, 1):
        for j in range(4):
            v = 102.75+j*17.5
            u = side*66
            for z in (4.2, 8.4, 12.6, 16.8):
                box('GalleryDeck', 'c1a481', u, v, 3.8, 6.5, z, .28)
                for edge in (-1, 1):
                    box('GalleryRail', '936e56', u+edge*1.8, v, .1, 6.5, z+.28, .96)
            for edge in (-1, 1):
                box('GalleryPost', 'd7bd9c', u+edge*1.8, v, .31, .48, 0, 17.12)
        for j in range(5):
            v = 94+j*17.5
            box('StairTower', 'b28c6b', side*39, v, 4.8, 6.5, 0, 20)
            box('StairWindow', '314759', side*36.54, v, .16, 3.1, .3, 18.2)
            box('TowerCap', 'ede0c5', side*39, v, 5.1, 6.8, 20, .34)
            for k in range(4):
                box('Landing', 'c4a486', side*36.4, v, .2, 3.3, 4.2*(k+1), .4)
            # Raised lantern spanning the ridge, with translucent-looking roof panels.
            u = side*53
            box('RoofLight', '8fa6ac', u, v, 14, 3.5, 19.35, .21)
            for k in range(-3,4):
                box('RoofLightRib', '98574a', u+k*2.25, v, .14, 3.6, 19.56, .13)
