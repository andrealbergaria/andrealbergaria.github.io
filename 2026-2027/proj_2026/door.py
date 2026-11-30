from OpenGL.GL import *
from OpenGL.GLUT import *

door_angle = 0.0

def draw_door():
    global door_angle

    glPushMatrix()

    # Posição da dobradiça
    glTranslatef(0, 0, 0)

    # Rodar em torno do eixo vertical
    glRotatef(door_angle, 0, 1, 0)

    # Deslocar a porta para que a extremidade
    # fique alinhada com a dobradiça
    glTranslatef(0.75, 1.1, 0)

    glColor3f(0.4, 0.2, 0.1)

    glPushMatrix()
    glScalef(1.5, 2.2, 0.08)
    glutSolidCube(1)
    glPopMatrix()

    glPopMatrix()