from OpenGL.GL import *
from OpenGL.GLUT import *


def draw_box(x, y, z, width, height, depth):
    glPushMatrix()
    glTranslatef(x, y, z)
    glScalef(width, height, depth)
    glutSolidCube(1)
    glPopMatrix()


def draw_cabinet(x, z):
    glPushMatrix()
    glTranslatef(x, 0, z)

    # Corpo do armário
    glColor3f(0.45, 0.25, 0.12)
    draw_box(0, 1.0, 0, 1.2, 2.0, 0.6)

    # Porta esquerda
    glColor3f(0.60, 0.35, 0.18)
    draw_box(-0.3, 1.0, 0.31, 0.58, 1.9, 0.04)

    # Porta direita
    draw_box(0.3, 1.0, 0.31, 0.58, 1.9, 0.04)

    # Puxadores
    glColor3f(0.85, 0.75, 0.45)
    draw_box(-0.05, 1.0, 0.35, 0.04, 0.15, 0.04)
    draw_box(0.05, 1.0, 0.35, 0.04, 0.15, 0.04)

    glPopMatrix()


def draw_cabinets():
    # Primeiro armário
    draw_cabinet(-5, -2)

    # Segundo armário
    draw_cabinet(3, -2)