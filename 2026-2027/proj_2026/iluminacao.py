from OpenGL.GL import *
from OpenGL.GLUT import *

def draw_ceiling_light(x, y, z):
    glPushMatrix()
    glTranslatef(x, y, z)

    # Difusor da lâmpada
    glColor3f(1.0, 1.0, 0.8)

    glPushMatrix()
    glScalef(0.8, 0.08, 0.35)
    from OpenGL.GLUT import glutSolidCube
    glutSolidCube(1)
    glPopMatrix()

    glPopMatrix()


def setup_lights():
    # Primeira fonte luminosa
    glEnable(GL_LIGHT0)
    glLightfv(GL_LIGHT0, GL_POSITION, [-3.0, 2.9, -1.5, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 1.0, 0.9, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])

    # Segunda fonte luminosa
    glEnable(GL_LIGHT2)
    glLightfv(GL_LIGHT2, GL_POSITION, [-3.0, 2.9, 1.5, 1.0])
    glLightfv(GL_LIGHT2, GL_DIFFUSE, [0.9, 0.9, 1.0, 1.0])
    glLightfv(GL_LIGHT2, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])

    # Atenuação das fontes
    glLightf(GL_LIGHT0, GL_CONSTANT_ATTENUATION, 1.0)
    glLightf(GL_LIGHT0, GL_LINEAR_ATTENUATION, 0.05)

    glLightf(GL_LIGHT2, GL_CONSTANT_ATTENUATION, 1.0)
    glLightf(GL_LIGHT2, GL_LINEAR_ATTENUATION, 0.05)

    # Luz da segunda divisão
    glEnable(GL_LIGHT3)

    glLightfv(GL_LIGHT3, GL_POSITION, [3.0, 2.8, 0.0, 1.0])

    glLightfv(GL_LIGHT3, GL_DIFFUSE, [1.0, 0.95, 0.8, 1.0])
    glLightfv(GL_LIGHT3, GL_SPECULAR, [1.0, 1.0, 1.0, 1.0])

    glLightf(GL_LIGHT3, GL_CONSTANT_ATTENUATION, 1.0)
    glLightf(GL_LIGHT3, GL_LINEAR_ATTENUATION, 0.05)
    glLightf(GL_LIGHT3, GL_QUADRATIC_ATTENUATION, 0.01)

    from OpenGL.GLUT import glutSolidCube

def draw_second_room_light():
    glPushMatrix()
    glTranslatef(3.0, 2.95, 0.0)

    glColor3f(1.0, 1.0, 0.8)

    glPushMatrix()
    glScalef(0.8, 0.08, 0.35)
    glutSolidCube(1)
    glPopMatrix()

    glPopMatrix()