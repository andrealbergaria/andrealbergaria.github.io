
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
def draw_box(x, y, z, width, height, depth):
    glPushMatrix()

    glTranslatef(x, y, z)
    glScalef(width, height, depth)

    glutSolidCube(1)

    glPopMatrix()

def draw_walls():
    glColor3f(0.8, 0.8, 0.8)

    # Back wall
    draw_box(0, 1.5, -3, 12, 3, 0.2)

    # Left wall
    draw_box(-6, 1.5, 0, 0.2, 3, 6)

    # Right wall
    draw_box(6, 1.5, 0, 0.2, 3, 6)
def draw_division_wall():
    glColor3f(0.75, 0.75, 0.75)

    # Left section
    draw_box(0, 1.5, -2.25, 0.2, 3, 1.5)

    # Right section
    draw_box(0, 1.5, 2.25, 0.2, 3, 1.5)

    # Above the door
    draw_box(0, 2.6, 0, 0.2, 0.8, 3)
def draw_floor():
    glColor3f(0.55, 0.55, 0.55)

    draw_box(
        0, -0.1, 0,
        12, 0.2, 6
    )

def draw_ceiling():
    glColor3f(0.9, 0.9, 0.9)

    draw_box(
        0, 3.1, 0,
        12, 0.2, 6
    )

def draw_office():
    draw_floor()
    draw_walls()
    draw_division_wall()
    draw_ceiling()