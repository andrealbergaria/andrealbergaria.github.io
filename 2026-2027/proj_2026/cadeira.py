
import sys
import math
import numpy as np
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from office import draw_office
from lamp import create_lamp
from lamp import place_lamp_on_desk
from lamp import attach_lamp_to_chair
from camera import Camera
import door
from door import draw_door
from computador import draw_computer
from estante import draw_bookshelf
from impressora import draw_printer
from iluminacao import draw_ceiling_light, setup_lights
from iluminacao import draw_second_room_light

from desk import draw_desk
from armarios import draw_cabinets

camera = Camera()

# Chair articulation state
seat_height = 1.4
seat_rotation = 0.0
backrest_angle = 0.0
headrest_angle = 0.0
chair_position = [0.0, 0.0, 0.0]
chair_rotation = 0.0

quadric = None



lamp = None
lamp_nodes = None
lamp_on_chair = False
chair_node = None

def setup_projection(width, height):

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    aspect = width / max(height, 1)

    gluPerspective(
        60.0,     # Campo de visão
        aspect,   # Proporção da janela
        0.1,      # Distância mínima
        100.0     # Distância máxima
    )

    glMatrixMode(GL_MODELVIEW)

def init():

    global quadric

    glEnable(GL_DEPTH_TEST)

    # Inicializar iluminação
    glEnable(GL_LIGHTING)
    glEnable(GL_NORMALIZE)
    glEnable(GL_COLOR_MATERIAL)

    glLightModelfv(
        GL_LIGHT_MODEL_AMBIENT,
        [0.35, 0.35, 0.35, 1.0]
    )

    setup_lights()

    # Criar objecto quadric
    quadric = gluNewQuadric()

def toggle_lamp_position():
    global lamp_on_chair

    lamp_on_chair = not lamp_on_chair

    if lamp_on_chair:
        # Coordenadas relativas à cadeira
        lamp.position = [0.0, 0.0, 0.0]
    else:
        # Coordenadas absolutas sobre a secretária
        lamp.position = [-3.0, 0.95, -1.5]

def create_chair(draw_base, draw_seat, draw_backrest, draw_headrest):

    root = Node("ChairRoot")

    # Base: independente da altura do assento
    base = Node("Base", draw_base)
    root.add_child(base)

    # Ajuste da altura
    seat_height = Node("SeatHeight")
    seat_height.position = np.array([0.0, 1.5, 0.0])
    root.add_child(seat_height)

    # Rotação independente do assento
    seat_rotation = Node("SeatRotation")
    seat_height.add_child(seat_rotation)

    # Assento
    seat = Node("Seat", draw_seat)
    seat_rotation.add_child(seat)

    # Articulação do encosto
    backrest_joint = Node("BackrestJoint")
    backrest_joint.position = np.array([0.0, 0.4, -0.5])
    seat.add_child(backrest_joint)

    backrest = Node("Backrest", draw_backrest)
    backrest_joint.add_child(backrest)

    # Articulação do apoio de cabeça
    headrest_joint = Node("HeadrestJoint")
    headrest_joint.position = np.array([0.0, 1.0, 0.0])
    backrest.add_child(headrest_joint)

    headrest = Node("Headrest", draw_headrest)
    headrest_joint.add_child(headrest)

    return root, {
        "base": base,
        "seat_height": seat_height,
        "seat_rotation": seat_rotation,
        "backrest_joint": backrest_joint,
        "headrest_joint": headrest_joint
    }


def material(color):
    glColor3f(*color)


def cube(pos, size, color):
    glPushMatrix()
    glTranslatef(*pos)
    glScalef(*size)
    material(color)
    glutSolidCube(1)
    glPopMatrix()


def cylinder(pos, radius, height, color, rotation=None):
    glPushMatrix()
    glTranslatef(*pos)

    if rotation:
        glRotatef(rotation[0], rotation[1], rotation[2], rotation[3])

    material(color)
    gluCylinder(quadric, radius, radius, height, 24, 4)
    gluDisk(quadric, 0, radius, 24, 1)

    glPushMatrix()
    glTranslatef(0, 0, height)
    gluDisk(quadric, 0, radius, 24, 1)
    glPopMatrix()

    glPopMatrix()


def sphere(pos, size, color):
    glPushMatrix()
    glTranslatef(*pos)
    glScalef(*size)
    material(color)
    glutSolidSphere(0.5, 24, 16)
    glPopMatrix()


def draw_base():
    # Central star-shaped base
    for i in range(5):
        angle = 2 * math.pi * i / 5

        x = 0.75 * math.cos(angle)
        z = 0.75 * math.sin(angle)

        glPushMatrix()
        glTranslatef(x / 2, 0.17, z / 2)
        glRotatef(-math.degrees(angle), 0, 1, 0)

        cube((0, 0, 0), (0.85, 0.13, 0.17),
             (0.18, 0.19, 0.21))

        glPopMatrix()

        # Wheel
        sphere((x, 0.12, z), (0.25, 0.22, 0.18),
               (0.06, 0.06, 0.07))

    # Central gas lift
    cylinder((0, 0.2, 0), 0.11, 0.95,
             (0.35, 0.36, 0.38))


def draw_seat():
    glPushMatrix()


    # Seat cushion
    cube((0, 0, 0), (1.3, 0.22, 1.15),
         (0.12, 0.15, 0.19))

    # Armrests
    for side in [-1, 1]:
        cube((side * 0.72, 0.35, 0),
             (0.14, 0.55, 0.85),
             (0.15, 0.16, 0.18))

        cube((side * 0.72, 0.65, 0),
             (0.25, 0.12, 0.9),
             (0.12, 0.13, 0.15))

    # Backrest articulation pivot
    glPushMatrix()
    glTranslatef(0, 0.12, -0.5)
    glRotatef(backrest_angle, 1, 0, 0)

    # Backrest
    cube((0, 0.65, -0.05),
         (1.05, 1.3, 0.20),
         (0.10, 0.13, 0.17))

    # Headrest articulation
    glPushMatrix()
    glTranslatef(0, 1.3, -0.05)
    glRotatef(headrest_angle, 1, 0, 0)

    cube((0, 0.22, 0),
         (0.75, 0.35, 0.20),
         (0.12, 0.15, 0.19))

    glPopMatrix()
    glPopMatrix()
    glPopMatrix()


seat_height = 1.5
seat_rotation = 0.0

def draw_chair():
    glPushMatrix()

    # Posição e rotação da cadeira
    glTranslatef(*chair_position)
    glRotatef(chair_rotation, 0, 1, 0)

    # Base da cadeira
    draw_base()

    # Transformações do assento
    glPushMatrix()

    glTranslatef(0, seat_height, 0)
    glRotatef(seat_rotation, 0, 1, 0)

    draw_seat()

    # Candeeiro acompanha o assento quando está colocado na cadeira
    if lamp is not None and lamp_on_chair:
        glPushMatrix()
        glTranslatef(0, 0.85, 0)
        lamp.render()
        glPopMatrix()

    glPopMatrix()
    glPopMatrix()


def draw_floor():
    material((0.55, 0.52, 0.46))
    glBegin(GL_QUADS)
    glNormal3f(0, 1, 0)
    glVertex3f(-5, 0, -5)
    glVertex3f(5, 0, -5)
    glVertex3f(5, 0, 5)
    glVertex3f(-5, 0, 5)
    glEnd()


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    # Aplicar a câmara
    apply_camera(camera)




    #gluLookAt(
    #    3, 3, 5,
    #    0, 1, 0,
    #    0, 1, 0
    #)
    #draw_office()
    draw_chair()
    draw_base()
    draw_joint()
    draw_head()
    #draw_door()
    #draw_desk()

    #draw_cabinets()
    #draw_computer()
    #draw_bookshelf(x=1,z=-2)
    #draw_printer()
    #draw_ceiling_light(-3, 2.95, -1.5)
    #draw_ceiling_light(-3, 2.95, 1.5)
    #draw_second_room_light()


    glutSwapBuffers()



def setup_projection(width, height):

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    aspect = width / max(height, 1)

    gluPerspective(
        60.0,     # Campo de visão
        aspect,   # Proporção da janela
        0.1,      # Distância mínima
        100.0     # Distância máxima
    )

    glMatrixMode(GL_MODELVIEW)

def apply_camera(camera):

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    target = camera.get_target()

    gluLookAt(
        camera.position[0],
        camera.position[1],
        camera.position[2],
        target[0],
        target[1],
        target[2],

        camera.up[0],
        camera.up[1],
        camera.up[2]
     )



def keyboard(key, x, y):

    global seat_height
    global seat_rotation
    global backrest_angle
    global headrest_angle
    global chair_rotation

    key = key.decode("utf-8").lower()

    # CAMERA CONTROLS
    if key == 'a':
        camera.move_forward()

    elif key == 'b':
        camera.move_backward()

    elif key == 'c':
        camera.move_left()

    elif key == 'd':
        camera.move_right()

    # CHAIR MOVEMENT
    elif key == 'e':
        chair_position[2] += 0.1

    elif key == 'f':
        chair_position[0] -= 0.1

    elif key == 'g':
        chair_rotation += 5

    elif key == 'h':
        chair_rotation -= 5

    # SEAT HEIGHT
    elif key == 'i':
        seat_height = min(1.9, seat_height + 0.05)

    elif key == 'j':
        seat_height = max(1.0, seat_height - 0.05)

    # SEAT ROTATION
    elif key == 'k':
        seat_rotation += 5

    elif key == 'l':
        seat_rotation -= 5

    # BACKREST
    elif key == 'm':
        backrest_angle = min(30, backrest_angle + 5)

    elif key == 'n':
        backrest_angle = max(-25, backrest_angle - 5)

    # HEADREST
    elif key == 'o':
        headrest_angle += 5

    elif key == 'p':
        headrest_angle -= 5

    # LAMP ARTICULATIONS
    elif key == '1':
        lamp_nodes["lower_joint"].rotation[2] += 5

    elif key == '2':
        lamp_nodes["lower_joint"].rotation[2] -= 5

    elif key == '3':
        lamp_nodes["upper_joint"].rotation[2] += 5

    elif key == '4':
        lamp_nodes["upper_joint"].rotation[2] -= 5

    elif key == '5':
        lamp_nodes["head_joint"].rotation[2] += 5

    elif key == '6':
        lamp_nodes["head_joint"].rotation[2] -= 5

    # DOOR
    elif key == 'q':
        door.door_angle = min(door.door_angle + 5, 90)

    elif key == 'r':
        door.door_angle = max(door.door_angle - 5, 0)

    # ATTACH / DETACH LAMP
    elif key == 's':
        toggle_lamp_position()

    # EXIT
    elif key == '\x1b':
        sys.exit(0)

    glutPostRedisplay()


def special_keys(key, x, y):

    if key == GLUT_KEY_LEFT:
        camera.rotate(-1, 0)

    elif key == GLUT_KEY_RIGHT:
        camera.rotate(1, 0)
    elif key == GLUT_KEY_UP:
        camera.rotate(0, 1)

    elif key == GLUT_KEY_DOWN:
        camera.rotate(0, -1)

    glutPostRedisplay()

def reshape(width, height):

    glViewport(0, 0, width, height)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    gluPerspective(
        60.0,                  # Campo de visão
        width / max(height, 1), # Proporção da janela
        0.1,                   # Distância mínima
        100.0                  # Distância máxima
    )

    glMatrixMode(GL_MODELVIEW)

def main():

    global lamp, lamp_nodes

    lamp, lamp_nodes = create_lamp()


    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)

    glutInitWindowSize(1000, 700)
    glutCreateWindow(b"Escritorio 3D")

    init()
    glEnable(GL_DEPTH_TEST)
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutSpecialFunc(special_keys)

    glutMainLoop()

if __name__ == "__main__":
    main()

