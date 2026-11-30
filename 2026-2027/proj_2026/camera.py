
import math
import numpy as np

class Camera:

    def __init__(self):

        # Posição inicial da câmara
        self.position = np.array([0.0, 2.0, 8.0])

        # Ângulos de orientação
        self.yaw = -90.0
        self.pitch = 0.0

        # Velocidades
        #self.speed = 0.15
        self.speed = 0.5
        self.sensitivity = 2.0

        self.update_vectors()

    def update_vectors(self):

        yaw_rad = math.radians(self.yaw)
        pitch_rad = math.radians(self.pitch)

        # Direcção da câmara
        self.front = np.array([
            math.cos(yaw_rad) * math.cos(pitch_rad),
            math.sin(pitch_rad),
            math.sin(yaw_rad) * math.cos(pitch_rad)
        ])

        self.front = self.front / np.linalg.norm(self.front)

        # Vector lateral
        world_up = np.array([0.0, 1.0, 0.0])

        self.right = np.cross(self.front, world_up)
        self.right = self.right / np.linalg.norm(self.right)

        # Vector vertical
        self.up = np.cross(self.right, self.front)
        self.up = self.up / np.linalg.norm(self.up)

    def move_forward(self):
        self.position += self.front * self.speed

    def move_backward(self):
        self.position -= self.front * self.speed

    def move_left(self):
        self.position -= self.right * self.speed

    def move_right(self):
        self.position += self.right * self.speed

    def rotate(self, dx, dy):

        self.yaw += dx * self.sensitivity
        self.pitch += dy * self.sensitivity

        # Limitar inclinação vertical
        self.pitch = max(-89.0, min(89.0, self.pitch))

        self.update_vectors()

    def get_target(self):

        return self.position + self.front
