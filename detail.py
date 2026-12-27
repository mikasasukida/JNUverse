# Visual approximation from BV1bh4y1S7QT at 00:37 and 01:25.
# Horizontal coordinates are in plan pixels, vertical coordinates in metres.
from math import sin,cos,pi,radians
from random import Random
from mathutils import Vector
from collections import defaultdict
from campus_axis import BRIDGES, NORTH, SOUTH, S, deck, world
from facades import campus_wings, library, residence
def build(items):
    parts=defaultdict(lambda:([],[]))
    rng=Random(37)
    def frame(x,y,angle=-24):
        a=radians(angle)
        def point(u,v,z):
            return Vector(((x-1250+u*cos(a)-v*sin(a))*S,(730-y-u*sin(a)-v*cos(a))*S,z))
        return point
    def axis(u,v,z):
        return Vector(world(u,v,z))
    def mesh(n,c,points,faces):
        vv,ff=parts[n,c]; k=len(vv)
        vv.extend(points)
        ff.extend(tuple(k+i for i in f) for f in faces)
    def rings(n,c,lo,hi):
        m=len(lo)
        faces=[tuple(reversed(range(m))),tuple(range(m,m*2))]
        faces.extend((i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m))
        mesh(n,c,lo+hi,faces)
    def box(n,c,u,v,w,d,z,h,f=axis):
        def rect(zz):
            return [f(u+i*w/2,v+j*d/2,zz) for i,j in [(-1,1),(1,1),(1,-1),(-1,-1)]]
        rings(n,c,rect(z),rect(z+h))
    def beam(n,c,p,q,r,t=None,m=6):
        a=(q-p).normalized(); b=a.orthogonal().normalized(); d=a.cross(b)
        circle=[b*cos(i*2*pi/m)+d*sin(i*2*pi/m) for i in range(m)]
        rings(n,c,[p+r*i for i in circle],[q+(t if t else r)*i for i in circle])
    def tree(u,v,h,f=axis):
        p=f(u,v,.12); top=p+Vector((0,0,h))
        beam('Trunks','715446',p,top,.18,.11)
        # Staggered crowns with uneven edges rather than stacked closed cones.
        tones = rng.choice([('426a42','658440'), ('315e46','4f8051'), ('587a3e','779347')])
        for i in range(4):
            a = i*2.4
            mid = p.lerp(top,.64+.067*i) + Vector((cos(a),sin(a),0))*h*.19
            radius = h*rng.uniform(.24,.33)
            verts = [mid-Vector((0,0,radius*.78)), mid+Vector((0,0,radius))]
            for j in range(6):
                b = a+j*pi/3
                verts.append(mid+Vector((cos(b),sin(b),rng.uniform(-.3,.3)))*radius)
            faces = []
            for j in range(6):
                k, l = 2+j, 2+(j+1)%6
                faces.extend([(0,l,k),(1,k,l)])
            mesh('Canopy',tones[i//2],verts,faces)

    # A shaded forecourt in front of the two new residence wings.
    for x, y in [(1042,473),(1087,443)]:
        f = frame(x,y,0)
        box('DormWalk','c6beb0',0,10,33,3,.12,.08,f)
        for j in range(-3,4):
            tree(j*4.8, 13.8, rng.uniform(6.2,10), f)
            box('DormHedge','64813a',j*4.8,13.8,4.4,2,.16,.64,f)
    for i in range(10):
        tree(-42-i*2, -24+i*2.1, rng.uniform(7,13))
        tree(-38-i*3.6, 46, rng.uniform(7,12))
        tree(40+i*3, -41, rng.uniform(8,12))
    for s in (-1,1):
        for j in range(12):
            tree(s*(7+4*j), 226+rng.uniform(-2,2), rng.uniform(8,15))
    # Shared station coordinates keep the slab, edge beams and rails aligned.
    def span(name, color, u, width, offset, depth):
        stations = list(range(NORTH, SOUTH+1, 2))
        verts = []
        faces = [(3, 2, 1, 0)]
        for v in stations:
            z = deck(v) + offset
            k = len(verts)
            for side, rise in [(-1, 0), (1, 0), (1, depth), (-1, depth)]:
                verts.append(axis(u + side*width/2, v, z+rise))
            if k:
                for i in range(4):
                    j = (i+1) % 4
                    faces.append((k-4+i, k-4+j, k+j, k+i))
        faces.append(tuple(range(k, k+4)))
        mesh(name, color, verts, faces)

    for u in BRIDGES:
        span('Deck', 'cec7b8', u, 7, -.54, .54)
        for v in [-19, -5, 11, 25]:
            box('PierFoot', 'bba286', u, v, 5.3, 2.15, -.08, .53)
            box('PierStem', 'c6af94', u, v, 4.4, 1.35, .45, deck(v)-1.26)
            box('PierCap', 'e2d5bd', u, v, 6.6, 1.9, deck(v)-.88, .46)
        for s in (-1, 1):
            edge = u + 3.36*s
            span('EdgeBeam', 'ae927a', edge, .3, -.78, .82)
            for h in (.38, .76, 1.13):
                span('Balustrade', 'f4efe3', edge, .12, h, .105)
            for v in range(NORTH, SOUTH+1, 2):
                box('Posts', 'e6ded0', edge, v, .22, .22, deck(v), 1.32)
            for v in range(-27, 34, 10):
                box('Lights', '454e52', edge, v, .09, .09, deck(v)+1.2, 2)
                box('Lantern', 'fff2bf', edge, v, .26, .26, deck(v)+3.2, .4)
            for v in range(-25, 34, 4):
                x = u + s*2.96
                box('Planters', '765449', x, v, .62, 2, deck(v)+.32, .43)
                box('Hedge', '426435', x, v, .71, 2.15, deck(v)+.75, .4)
                for j in (-.7, 0, .7):
                    box('Bougainvillea', rng.choice(('ba3255','dc5266')), x+s*.15,
                        v+j, .54, .66, deck(v)+.99, rng.uniform(.23,.48))

    box('NorthPlaza', 'cbc8ba', 0, -47.5, 88, 33, .125, .08)
    for j in range(-8,9):
        box('NorthGrid','888f90',j*5,-47.5,.17,33,.206,.012)
    for j in range(7):
        box('NorthGrid','888f90',0,-32-j*5,88,.17,.219,.012)
    for u in range(-18,19,6):
        tree(u,-33,rng.uniform(5,8))
    for sign in (-1,1):
        for j in range(6):
            tree(sign*(38+5*j),-37,rng.uniform(6,9))
            tree(sign*(34+5*j),69,rng.uniform(7,11))
    # Cap the waterfront except at the two bridge entries.
    for v in (NORTH, SOUTH):
        for u, w in [(0,46),(-32.5,5),(32.5,5)]:
            box('Quay','ae927a',u,v,w,.55,-.07,.44)
            box('QuayCap','e1d4bf',u,v,w,.64,.37,.09)
    library(box, tree)
    def palm(u, v):
        height = rng.uniform(7.4, 9.1)
        crown = axis(u, v, height)
        beam('PalmTrunk', '8a7052', axis(u,v,.21), crown, .29, .19, 8)
        for j in range(12):
            angle = 2.4*j
            length = 3.8-(j%3)*.63
            rise = 1.3+(j%3)*.67
            tip = Vector((cos(angle),sin(angle),0))
            lateral = Vector((-sin(angle),cos(angle),0))
            verts = [crown]
            for k in (1,2):
                mid = crown + tip*(length*k/3) + Vector((0,0,rise*k/3-.36*k*k))
                verts.extend([mid-lateral*.47, mid+Vector((0,0,.29)), mid+lateral*.47])
            verts.append(crown + tip*length + Vector((0,0,rise-3.05)))
            mesh('Fronds', ('34694b','54823d','78954d')[j%3], verts,
                 [(0,1,2),(0,2,3),(1,4,5,2),(2,5,6,3),(4,7,5),(5,7,6)])

    box('Square','d6cfc1',0,52.5,70,31,.12,.085)
    for i in range(-6,7):
        box('Inlay','a99d91',5*i,52.5,.22,31,.205,.015)
    for i in range(6):
        box('Inlay','b1a698',0,40+5*i,70,.2,.222,.015)
    for v in (73,206):
        box('Crossing','777d7c',0,v,94,10,.1,.145)
        for x in (-26,26):
            for j in range(11):
                box('Zebra','fff9ed',x,v-4+j*.8,5,.4,.245,.015)
        for x in range(-44,45,6):
            box('RoadStripe','f7f1cf',x,v,3,.12,.246,.012)
    for s in (-1,1):
        for v in (44,58):
            box('Hedge','5f8643',s*16,v,3,8,.21,.58)
        box('Promenade','dbd7cb',s*26,139.5,13,123,.1,.092)
        for i in range(15):
            v = 82+8*i
            box('Paving','aca89e',s*26,v,13,.52,.195,.025)
            if i < 9:
                tree(s*19, v, rng.uniform(7,10))
            else:
                palm(s*15,v)
                palm(s*21,v)
            tree(s*34, v, rng.uniform(8,12))
        for x in (20,32):
            box('PavingEdge','938b81',s*x,139.5,.19,123,.195,.02)
    box('LawnBase','c6bca9',0,139.5,39,123,.11,.06)
    for i in range(4):
        box('Lawn','88ad4b',0,85+15*i,36,11,.17,.065)
        box('Parterre','64813a',0,85+15*i,30,3,.235,.19)
        for j in range(-6,7):
            box('Bedding','b65056' if j%2 else 'eba870',j*2.2,85+15*i,2,1.7,.425,.17)
    box('Lawn','80a749',0,163.5,36,54,.17,.065)
    box('SculptureGarden','4f7543',0,164,6,35,.235,.68)
    box('SculptureGarden','c3c8bc',0,164,5,34,.915,.06)
    for i,c in enumerate(['b45278','dc8055','d6b642','7497a3','8974a0','af617f']):
        beam('ArtMarkers',c,axis(-.85,150+i*5,1),axis(.85,152+i*5,4.8),.55,.28)
    box('GatePlaza','d6cfc1',0,215,60,28,.095,.092)
    for i in range(-4,5):
        box('GatePaving','aaa498',6*i,220,.33,17,.19,.025)
    for i in range(5):
        box('GatePaving','a99d91',0,212+i*4,60,.21,.22,.01)
    for s in (-1,1):
        box('GateFoot','e0dcd5',16.5*s,215,3.9,4.3,.23,.84)
        for j in range(6):
            tree(s*(24+6*j),212,rng.uniform(8,11))
    box('Garden','5c853d',0,51,13,7,.21,.45)
    box('Plinth','343d42',0,51,6,3,.66,1.6)
    for i in range(43):
        a=i*2.4; r=rng.uniform(1.7,4.8)
        p=axis(0,51,2.26); q=axis(.28*cos(a),51+.28*sin(a),5.4)
        end=axis(r*cos(a),51+r*sin(a),14-r*1.1+rng.random()*2)
        beam('RedTree','a82f38',p,q,.14,.09)
        beam('RedTree','d3433f',q,end,.102,.055)
    # White gateway seen beyond lawns. Conceptual span and thickness.
    for j in range(32):
        def arc(k,r,v):
            a=k*pi/32
            return axis(r*cos(a),215+v,.25+r*S*sin(a))
        rings('Gateway','fffdf6',[arc(k,r,-1.4) for k,r in [(j,18),(j+1,18),(j+1,15),(j,15)]],
              [arc(k,r,1.4) for k,r in [(j,18),(j+1,18),(j+1,15),(j,15)]])
    campus_wings(box)
    # Repeated facade types based on the aerial, no inferred room interiors.
    for it in items:
        n=it['name']; h=it['height']
        if n=='Library':
            it['color']='cdb292'
        if not n.startswith(('North','T5','T6','T7','South','Lakefront')):continue
        p=[Vector(a) for a in it['outline']]
        center=sum(p,Vector((0,0)))/4
        w=(p[1]-p[0]).length/S; d=(p[2]-p[1]).length/S
        dorm=n.startswith(('North','T'))
        f=frame(1250+center.x/S,730-center.y/S,0 if dorm else -24)
        if n in ('T6','T7'):
            residence(it, box, f, w, d)
            continue
        it['color']='d1b18a' if n in ('South1','South2') else 'e7d8bd'
        floors=round(h/(3.72 if dorm else 4.15))
        step=h/floors
        box(n+'Base','81594d',0,0,w+.16,d+.16,.02,step-.05,f)
        if d>w and not dorm:continue
        roof='8d4840' if dorm else '405366'
        box(n+'Eave','ede4d5',0,0,w+.8,d+.8,h,.42,f)
        def rr(wd,dp,z):
            return [f(i*wd/2,j*dp/2,z) for i,j in [(-1,1),(1,1),(1,-1),(-1,-1)]]
        rings(n+'Roof',roof,rr(w+.75,d+.75,h+.42),rr(w-2.3,d*.36,h+2.4))
        bays=max(3,round(w/2.65))
        for s in [-1,1]:
            for k in range(floors):
                z=k*step
                box(n+'Glass','3a505e',0,s*(d/2+.102),w-1.2,.065,z+.8,step*.6,f)
                if dorm:
                    box(n+'Slab','b1927c',0,s*(d/2+.3),w-1.1,.61,z+.28,.21,f)
                    box(n+'Rail','e3dad0',0,s*(d/2+.57),w-1.1,.08,z+1.18,.1,f)
            for k in range(bays+1):
                box(n+'Pier',it['color'],(w-1.05)*(k/bays-.5),s*(d/2+.25),.39,.56,.2,h-.2,f)
    return parts
