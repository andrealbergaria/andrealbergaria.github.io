from OpenGL.GL import *
from OpenGL.GLUT import *


def draw_box(x, y, z, width, height, depth):
    glPushMatrix()

    glTranslatef(x, y, z)
    glScalef(width, height, depth)

    glutSolidCube(1)

    glPopMatrix()


def draw_desk(x=-3, z=-1.5):
    glPushMatrix()

    # Posicionar a secretária na divisão
    glTranslatef(x, 0, z)

    # Madeira
    glColor3f(0.45, 0.25, 0.12)

    # Tampo
    draw_box(0, 0.8, 0, 2.0, 0.12, 1.2)

    # Quatro pernas
    leg_positions = [
        (-0.85, -0.45),
        (0.85, -0.45),
        (-0.85, 0.45),
        (0.85, 0.45)
    ]

    for leg_x, leg_z in leg_positions:
        draw_box(leg_x, 0.375, leg_z, 0.12, 0.75, 0.12)

    # Estrutura de suporte por baixo do tampo
    draw_box(0, 0.68, -0.45, 1.8, 0.12, 0.08)
    draw_box(0, 0.68, 0.45, 1.8, 0.12, 0.08)

    glPopMatrix()