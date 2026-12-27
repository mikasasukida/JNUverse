"""Details inferred from Panyu campus footage. Horizontal units are plan pixels."""


def library(box, tree):
    # Panyu gallery photo 9487373d: pale frame, deep reveals, fine vertical
    # screens, warm two-tier eaves and a red inscription on the right pier.
    box('LibraryGlass', '364958', 0, -63.92, 81, .14, .22, 28.9)
    for k in range(7):
        z = .22 + k*4.12
        box('Spandrel', '665d53', 0, -63.79, 81, .12, z+3.41, .67)
        box('Transom', '9f927d', 0, -63.71, 81, .08, z+2.32, .075)
    for bay in range(7):
        x = (bay-3)*11.2
        for j in range(-3, 4):
            heavy = j % 2
            box('LibraryScreen', 'e6cfaa' if heavy else 'bfa681',
                x+j*1.25, -63.56, .24 if heavy else .10, .68, 4.1, 24.9)
        for j in (-1, 1):
            box('LibraryReveal', '986745', x+j*5.01, -63.42, .29, .97, .2, 28.86)
    for j in range(8):
        x = (j-3.5)*11.2
        box('LibraryFin', 'ebd7b7', x, -63.31, 1.02, 1.5, .2, 29)
        box('FinCap', 'f6e6c9', x, -63.23, 1.45, 1.71, 28.32, .7)
    for s in (-1, 1):
        box('LibraryCorner', 'e5ccaa', s*40.83, -63.45, 2.34, 1.23, .2, 29)
    box('LibraryCornice', 'f1dfc0', 0, -63.1, 84.7, 1.5, 4.05, .56)
    box('LibraryCornice', 'f1dfc0', 0, -63.1, 84.7, 1.5, 29, .91)
    box('LibraryRoof', '79513e', 0, -73.5, 85.6, 22.9, 29.91, .36)
    box('LibraryRoof', 'a47755', 0, -73.5, 84.9, 22, 30.27, .24)
    box('RoofParapet', 'd4bf9e', 0, -73.5, 82, 18, 30.51, .89)
    box('RoofInset', '91887b', 0, -73.5, 81, 17, 31.4, .02)
    box('LibraryLantern', '364958', 0, -74, 25, 8, 31.42, 1.64)
    box('LanternEave', '79513e', 0, -74, 26, 9, 33.06, .31)
    for j in range(-5, 6):
        box('LanternRib', 'd4bf9e', j*2.4, -70, .18, .3, 31.42, 1.64)
    box('LibraryEntry', '243847', 0, -62.42, 11.3, .26, .21, 3.87)
    for j in range(-5, 6):
        box('DoorFrame', 'bca47d', j, -62.25, .07, .12, .21, 3.78)
    box('EntryCanopy', '79513e', 0, -60.9, 14, 4.1, 3.96, .38)
    for x in (-5, -2, 2, 5):
        box('EntranceColumn', 'cfbda6', x, -59.3, .3, .3, .2, 3.76)
    for s in (-1, 1):
        x = s*25
        box('ReadingRoom', '304752', x, -54.5, 26, 19, .2, 3.81)
        for j in range(-6, 7):
            box('TerracePost', 'd4bf9e', x+2*j, -44.94, .18, .26, .2, 5.37)
        box('Terrace', 'e8d5b7', x, -54.5, 26.6, 19.4, 4.01, .6)
        for z in (4.93, 5.48):
            box('TerraceRail', 'dfc8a3', x, -44.94, 26, .14, z, .16)
        for side in (-1, 1):
            box('TerraceEdge', 'cfbda6', x+side*13, -54.5, .36, 19, 4.61, .82)
        for j in range(22):
            box('LibrarySteps', 'dcd5c6', s*10, -50.4-j*.315, 4, .315,
                .205, (4.61-.205)*(j+1)/22)
        box('StairLanding', 'dcd5c6', s*10, -59.89, 4, 5.43, .205, 4.405)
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
