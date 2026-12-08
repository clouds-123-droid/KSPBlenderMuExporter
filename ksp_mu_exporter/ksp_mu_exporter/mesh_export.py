import bpy


def get_mesh_data(obj):

    mesh = obj.data.copy()

    mesh.calc_loop_triangles()

    vertices = []
    normals = []
    uvs = []
    triangles = []

    #
    # Vertices
    #

    for vertex in mesh.vertices:

        vertices.append(
            (
                vertex.co.x,
                vertex.co.y,
                vertex.co.z
            )
        )

    #
    # UV Layer
    #

    uv_layer = None

    if mesh.uv_layers.active:
        uv_layer = mesh.uv_layers.active.data

    #
    # Triangles
    #

    for tri in mesh.loop_triangles:

        triangles.append(
            (
                tri.vertices[0],
                tri.vertices[1],
                tri.vertices[2]
            )
        )

        #
        # Normals + UVs
        #

        for loop_index in tri.loops:

            loop = mesh.loops[loop_index]

            normals.append(
                (
                    loop.normal.x,
                    loop.normal.y,
                    loop.normal.z
                )
            )

            if uv_layer:

                uv = uv_layer[loop_index].uv

                uvs.append(
                    (
                        uv.x,
                        uv.y
                    )
                )

            else:

                uvs.append(
                    (
                        0.0,
                        0.0
                    )
                )

    return {
        "name": obj.name,
        "vertices": vertices,
        "normals": normals,
        "uvs": uvs,
        "triangles": triangles
    }


def get_all_meshes():

    meshes = []

    for obj in bpy.context.scene.objects:

        if obj.type == 'MESH':

            meshes.append(
                get_mesh_data(obj)
            )

    return meshes
