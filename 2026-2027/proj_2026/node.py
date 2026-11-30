
import numpy as np
from OpenGL.GL import *


class Node:
    def __init__(self, name, draw_function=None):
        self.name = name
        self.draw_function = draw_function
        self.children = []

        self.position = np.array([0.0, 0.0, 0.0])
        self.rotation = np.array([0.0, 0.0, 0.0])
        self.scale = np.array([1.0, 1.0, 1.0])

    def add_child(self, child):
        self.children.append(child)

    def translate(self, x, y, z):
        self.position += np.array([x, y, z])

    def rotate(self, x, y, z):
        self.rotation += np.array([x, y, z])

    def get_local_transform(self):
        glTranslatef(*self.position)

        glRotatef(self.rotation[0], 1, 0, 0)
        glRotatef(self.rotation[1], 0, 1, 0)
        glRotatef(self.rotation[2], 0, 0, 1)

        glScalef(*self.scale)

    def render(self):
        glPushMatrix()

        self.get_local_transform()

        if self.draw_function:
            self.draw_function()

        for child in self.children:
            child.render()

        glPopMatrix()

    def remove_child(self, child):
        if child in self.children:
            self.children.remove(child)