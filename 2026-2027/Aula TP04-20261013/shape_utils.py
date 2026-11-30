import numpy as np

def _normalize(v, eps=1e-12):
    v = np.asarray(v, dtype=float)
    n = np.linalg.norm(v)
    return v if n < eps else v / n

def cria_piramide(apice, centro_base, lado=1.0):
    #Cria uma pirâmide de base quadrangular:

    apice = np.asarray(apice, dtype=float)
    c = np.asarray(centro_base, dtype=float)
    h = float(lado) * 0.5

    n = _normalize(apice - c)

    aux = np.array([0.0, 1.0, 0.0], dtype=float)
    if abs(np.dot(aux, n)) > 0.999:
        aux = np.array([1.0, 0.0, 0.0], dtype=float)

    u = _normalize(np.cross(aux, n))
    v = np.cross(n, u)  # já ortogonal a u e n

    p0 = c - h*u - h*v
    p1 = c + h*u - h*v
    p2 = c + h*u + h*v
    p3 = c - h*u + h*v

    verts = np.vstack([p0, p1, p2, p3, apice])

    polys = [
        [0, 1, 2, 3, 0],  # base
        [0, 1, 4, 0],     # face 1
        [1, 2, 4, 1],     # face 2
        [2, 3, 4, 2],     # face 3
        [3, 0, 4, 3]      # face 4
    ]

    return {"verts": verts, "polys": polys}


def cria_cubo(centro, lado=1.0):
    #Cria um cubo alinhado com os eixos (axis-aligned cube).

    c = np.asarray(centro, dtype=float)
    h = lado / 2.0  # metade do lado

    verts = np.array([
        [c[0] - h, c[1] - h, c[2] - h],  # 0 - canto "inferior esquerdo" (frente)
        [c[0] + h, c[1] - h, c[2] - h],  # 1
        [c[0] + h, c[1] + h, c[2] - h],  # 2
        [c[0] - h, c[1] + h, c[2] - h],  # 3
        [c[0] - h, c[1] - h, c[2] + h],  # 4 - canto "inferior esquerdo" (trás)
        [c[0] + h, c[1] - h, c[2] + h],  # 5
        [c[0] + h, c[1] + h, c[2] + h],  # 6
        [c[0] - h, c[1] + h, c[2] + h],  # 7
    ], dtype=float)

    # Faces do cubo (fechadas)
    polys = [
        [0, 1, 2, 3, 0],  # frente  (z = -h)
        [4, 5, 6, 7, 4],  # trás    (z = +h)
        [0, 4, 7, 3, 0],  # esquerda
        [1, 5, 6, 2, 1],  # direita
        [3, 2, 6, 7, 3],  # topo
        [0, 1, 5, 4, 0],  # base
    ]

    return {"verts": verts, "polys": polys}

import numpy as np

def junta_objectos(objectos):
    #Junta vários objectos do tipo {"verts": Nx3, "polys": [[...], ...]}
    verts_acum = []
    polys_acum = []
    offset = 0

    for i, obj in enumerate(objectos):
        V = np.asarray(obj["verts"], dtype=float)
        P = obj["polys"]
        verts_acum.append(V)

        for poly in P: polys_acum.append([int(idx) + offset for idx in poly])

        offset += V.shape[0]

    if len(verts_acum) == 0:
        return {"verts": np.zeros((0,3), dtype=float), "polys": []}

    verts_final = np.vstack(verts_acum)
    return {"verts": verts_final, "polys": polys_acum}

