"""Run with plain Python after export. Checks geometry, not UE physics."""
import math
import re
from pathlib import Path
from campus_axis import BRIDGES, NORTH, SOUTH, deck, world

ROOT = Path(__file__).resolve().parent


def load():
    with (ROOT/'Data/scene.txt').open() as stream:
        for line, row in enumerate(stream, 1):
            color, *fields = row.split()
            assert re.fullmatch('[0-9a-f]{6}', color), line
            assert 9 <= len(fields) <= 9000 and len(fields) % 9 == 0, line
            values = list(map(float, fields))
            assert all(map(math.isfinite, values)), line
            for i in range(0, len(values), 9):
                ax,ay,az,bx,by,bz,cx,cy,cz = values[i:i+9]
                u,v,w = bx-ax, by-ay, bz-az
                r,s,t = cx-ax, cy-ay, cz-az
                nz = u*s-v*r
                assert max(abs(nz),abs(v*t-w*s),abs(w*r-u*t)) > 1e-10, line
                yield color, (ax,ay,az,u,v,w,r,s,t,nz)


def top(triangles, north, east):
    hits = []
    for color, (x,y,z,u,v,w,r,s,t,nz) in triangles:
        if nz <= 0:
            continue
        a = ((north-x)*s - (east-y)*r)/nz
        b = ((east-y)*u - (north-x)*v)/nz
        if min(a,b,1-a-b) >= -1e-7:
            hits.append((z + a*w + b*t, color))
    return max(hits)


def check():
    tris = list(load())
    surface = [tri for tri in tris if tri[0] in ('cec7b8', '438d89')]
    for u in BRIDGES:
        for i in range(2*(SOUTH-NORTH)):
            v = NORTH + .25 + i/2
            x,y,z = world(u, v, deck(v))
            h, color = top(surface, y, x)
            assert color == 'cec7b8' and abs(h-z) < .005, (u,v,h)
        for v in (NORTH-.25, SOUTH+.25):
            x,y,_ = world(u,v,0)
            h, color = top(tris, y, x)
            assert color in ('cbc8ba','d6cfc1','888f90','a99d91','b1a698')
            assert abs(h-deck(NORTH)) < .05, (u,v,h)
    source = (ROOT/'Source/JNUverse/Campus.cpp').read_text()
    views = source.split('const FVector P[]=',1)[1].split(';',1)[0]
    positions = re.findall(r'FVector\(([^)]+)\)', views)
    assert len(positions) == 4
    for key, position in enumerate(positions[1:],2):
        north, east, z = map(float, position.split(','))
        h, color = top(tris, north, east)
        assert .96 <= z-h <= 1.25, (key, z, h)
        if key == 2:
            assert color == 'cec7b8'
        print(f'View {key}: top {h:.3f} m, start {z:.3f} m')
    print(f'OK: {len(tris)} triangles, both bridge profiles and four approaches')


if __name__ == '__main__':
    check()
