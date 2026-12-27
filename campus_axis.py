"""Local campus grid. Horizontal offsets use plan pixels, elevations use metres."""
from math import cos, sin, radians

S = 210 / 137
BRIDGES = (-26.5, 26.5)
NORTH = -31
SOUTH = 37


def plan(u, v):
    """Project a point on the central axis grid back to the plan image."""
    a = radians(-24)
    return (1212 + u*cos(a) - v*sin(a), 744 + u*sin(a) + v*cos(a))


def world(u, v, z):
    x, y = plan(u, v)
    return ((x - 1250)*S, (730 - y)*S, z)


def deck(v):
    # Parabolic grade, flush with the two plazas. Approximate, not surveyed.
    t = (v - NORTH) / (SOUTH - NORTH)
    return .245 + 3.2 * 4*t*(1-t)
