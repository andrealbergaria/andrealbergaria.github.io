from OpenGL.GL import *
from OpenGL.GLUT import *


def draw_box(x, y, z, width, height, depth):
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(width, height, depth)
    glutSolidCube(1)
    glPopMatrix()


def draw_computer():
    glPushMatrix()

    # Monitor
    glColor3f(0.08, 0.08, 0.08)
    draw_box(0, 1.35, 0, 0.9, 0.6, 0.08)

    # Ecrã
    glColor3f(0.1, 0.25, 0.4)
    draw_box(0, 1.35, 0.045, 0.82, 0.52, 0.01)

    # Suporte do monitor
    glColor3f(0.25, 0.25, 0.25)
    draw_box(0, 1.0, 0, 0.12, 0.3, 0.12)

    # Base do monitor
    draw_box(0, 0.84, 0, 0.4, 0.04, 0.25)

    # Teclado
    glColor3f(0.12, 0.12, 0.12)
    draw_box(0, 0.87, 0.4, 0.65, 0.04, 0.22)

    # Rato
    glColor3f(0.2, 0.2, 0.2)
    draw_box(0.48, 0.88, 0.4, 0.12, 0.05, 0.18)

    glPopMatrix()