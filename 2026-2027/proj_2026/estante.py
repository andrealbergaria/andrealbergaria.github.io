
from OpenGL.GL import *
from OpenGL.GLUT import *


def draw_box(x, y, z, width, height, depth):
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(width, height, depth)
    glutSolidCube(1)
    glPopMatrix()


def draw_book(x, y, z, color):
    glColor3f(*color)
    draw_box(x, y, z, 0.13, 0.38, 0.22)


def draw_bookshelf(x=3, z=-2):
    glPushMatrix()
    glTranslatef(x, 0, z)

    # Estrutura da estante
    glColor3f(0.40, 0.22, 0.10)

    # Laterais
    draw_box(-0.9, 1.25, 0, 0.12, 2.5, 0.5)
    draw_box(0.9, 1.25, 0, 0.12, 2.5, 0.5)

    # Parte superior e inferior
    draw_box(0, 2.5, 0, 1.9, 0.12, 0.5)
    draw_box(0, 0.06, 0, 1.9, 0.12, 0.5)

    # Prateleiras intermédias
    draw_box(0, 0.85, 0, 1.8, 0.10, 0.5)
    draw_box(0, 1.65, 0, 1.8, 0.10, 0.5)

    # Livros da primeira prateleira
    books = [
        (-0.65, 0.35, (0.8, 0.1, 0.1)),
        (-0.48, 0.35, (0.1, 0.2, 0.8)),
        (-0.31, 0.35, (0.1, 0.6, 0.2)),
        (-0.14, 0.35, (0.8, 0.6, 0.1)),
        (0.03, 0.35, (0.5, 0.2, 0.7)),
    ]

    for bx, by, color in books:
        draw_book(bx, by, 0, color)

    # Livros da segunda prateleira
    books = [
        (-0.65, 1.15, (0.1, 0.5, 0.7)),
        (-0.48, 1.15, (0.7, 0.2, 0.1)),
        (-0.31, 1.15, (0.3, 0.3, 0.3)),
        (-0.14, 1.15, (0.8, 0.4, 0.1)),
        (0.03, 1.15, (0.2, 0.6, 0.3)),
    ]

    for bx, by, color in books:
        draw_book(bx, by, 0, color)

    glPopMatrix()
