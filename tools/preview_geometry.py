"""Shared isometric geometry for the structure blueprint generators."""


def project(x, y, z):
    return (195 + (x - z) * 27, 154 + (x + z) * 13.5 - y * 27)


def polygon(points, color):
    coords = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{coords}" fill="{color}" stroke="#554639" stroke-width=".65"/>'


def shade(color, factor):
    values = (int(color[index:index + 2], 16) for index in (1, 3, 5))
    return "#" + "".join(f"{int(value * factor):02x}" for value in values)


def cuboid(x, y, z, width, height, depth, color):
    p = lambda dx, dy, dz: project(x + dx, y + dy, z + dz)
    top = [p(0, height, 0), p(width, height, 0), p(width, height, depth), p(0, height, depth)]
    left = [p(0, height, depth), p(width, height, depth), p(width, 0, depth), p(0, 0, depth)]
    right = [p(width, height, 0), p(width, height, depth), p(width, 0, depth), p(width, 0, 0)]
    return polygon(left, shade(color, .78)) + polygon(right, shade(color, .64)) + polygon(top, color)
