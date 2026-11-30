
from OpenGL.GL import *
from OpenGL.GLUT import *

import numpy as np
from node import Node


LOWER_ARM_LENGTH = 0.8
UPPER_ARM_LENGTH = 0.7


def draw_base():
    glColor3f(0.18, 0.18, 0.20)

    glPushMatrix()
    glScalef(0.35, 0.08, 0.35)
    glutSolidCube(1)
    glPopMatrix()

    # Articulação inferior
    glColor3f(0.35, 0.35, 0.38)
    glutSolidSphere(0.09, 20, 20)


def create_arm(length, width=0.07, depth=0.07):
    def draw():
        glColor3f(0.75, 0.75, 0.78)

        glPushMatrix()
        glTranslatef(0, length / 2, 0)
        glScalef(width, length, depth)
        glutSolidCube(1)
        glPopMatrix()

    return draw


def draw_joint():
    glColor3f(0.25, 0.25, 0.28)
    glutSolidSphere(0.09, 20, 20)


def draw_head():
    # Corpo da cabeça
    glColor3f(0.20, 0.20, 0.23)

    glPushMatrix()
    glScalef(0.25, 0.18, 0.25)
    glutSolidCube(1)
    glPopMatrix()

    # Abajur cónico, orientado para baixo
    glColor3f(0.85, 0.85, 0.88)

    glPushMatrix()
    glTranslatef(0, -0.10, 0)
    glRotatef(90, 1, 0, 0)
    glutSolidCone(0.18, 0.30, 24, 16)
    glPopMatrix()

    # A fonte luminosa está na cabeça.
    # A posição e direção são transformadas pelo ModelView atual.
    glEnable(GL_LIGHT1)

    glLightfv(
        GL_LIGHT1,
        GL_POSITION,
        [0.0, -0.12, 0.0, 1.0]
    )

    glLightfv(
        GL_LIGHT1,
        GL_SPOT_DIRECTION,
        [0.0, -1.0, 0.0]
    )

    glLightf(GL_LIGHT1, GL_SPOT_CUTOFF, 35.0)
    glLightf(GL_LIGHT1, GL_SPOT_EXPONENT, 12.0)

    glLightf(GL_LIGHT1, GL_CONSTANT_ATTENUATION, 1.0)
    glLightf(GL_LIGHT1, GL_LINEAR_ATTENUATION, 0.08)
    glLightf(GL_LIGHT1, GL_QUADRATIC_ATTENUATION, 0.02)

    glLightfv(
        GL_LIGHT1,
        GL_DIFFUSE,
        [1.0, 0.95, 0.80, 1.0]
    )

    glLightfv(
        GL_LIGHT1,
        GL_SPECULAR,
        [1.0, 1.0, 0.9, 1.0]
    )


def create_lamp():

    root = Node("LampRoot")

    # Base do candeeiro
    base = Node("LampBase", draw_base)
    root.add_child(base)

    # Primeira articulação
    lower_joint = Node("LowerJoint")
    lower_joint.position = np.array([0.0, 0.04, 0.0])
    root.add_child(lower_joint)

    # Primeiro braço
    lower_arm = Node(
        "LowerArm",
        create_arm(LOWER_ARM_LENGTH)
    )
    lower_joint.add_child(lower_arm)

    # Segunda articulação
    upper_joint = Node("UpperJoint")
    upper_joint.position = np.array(
        [0.0, LOWER_ARM_LENGTH, 0.0]
    )
    lower_arm.add_child(upper_joint)

    # Segundo braço
    upper_arm = Node(
        "UpperArm",
        create_arm(UPPER_ARM_LENGTH)
    )
    upper_joint.add_child(upper_arm)

    # Articulação da cabeça
    head_joint = Node("HeadJoint")
    head_joint.position = np.array(
        [0.0, UPPER_ARM_LENGTH, 0.0]
    )
    upper_arm.add_child(head_joint)

    # Cabeça e fonte luminosa
    head = Node("Head", draw_head)
    head_joint.add_child(head)

    nodes = {
        "root": root,
        "lower_joint": lower_joint,
        "upper_joint": upper_joint,
        "head_joint": head_joint
    }

    return root, nodes

def place_lamp_on_desk(root, chair):
    chair.remove_child(root)
    root.position = [-3.0, 0.95, -1.5]


def attach_lamp_to_chair(root, chair):
    chair.remove_child(root)

    root.position = [0.0, 1.8, 0.0]
    chair.add_child(root)