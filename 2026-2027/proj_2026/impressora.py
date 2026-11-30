
from OpenGL.GL import *
from OpenGL.GLUT import *


def draw_box(x, y, z, width, height, depth):
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(width, height, depth)
    glutSolidCube(1)
    glPopMatrix()


def draw_printer(x=-2.4, z=-1.5):
    glPushMatrix()
    glTranslatef(x, 0, z)

    # Corpo principal
    glColor3f(0.65, 0.67, 0.70)
    draw_box(0, 0.98, 0, 0.8, 0.35, 0.65)

    # Tampa superior
    glColor3f(0.25, 0.27, 0.30)
    draw_box(0, 1.18, 0, 0.82, 0.08, 0.67)

    # Tabuleiro de saída de papel
    glColor3f(0.35, 0.36, 0.38)
    draw_box(0, 0.78, 0.36, 0.55, 0.04, 0.25)

    # Folhas de papel
    glColor3f(0.95, 0.95, 0.95)
    draw_box(0, 0.83, 0.36, 0.45, 0.025, 0.18)

    # Painel frontal
    glColor3f(0.12, 0.12, 0.14)
    draw_box(0.22, 1.02, 0.33, 0.20, 0.12, 0.025)

    # Botão de alimentação
    glColor3f(0.1, 0.7, 0.2)
    draw_box(0.28, 1.12, 0.35, 0.04, 0.025, 0.025)

    # Gaveta de papel
    glColor3f(0.48, 0.50, 0.53)
    draw_box(0, 0.88, -0.33, 0.65, 0.12, 0.025)

    glPopMatrix()
