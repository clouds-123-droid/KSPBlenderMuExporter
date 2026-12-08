import struct

from .mesh_export import get_all_meshes
from .material_export import get_all_materials


def write_string(file, text):

    encoded = text.encode("utf-8")

    file.write(
        struct.pack(
            "<I",
            len(encoded)
        )
    )

    file.write(encoded)


def write_mu(filepath):

    meshes = get_all_meshes()
    materials = get_all_materials()

    with open(filepath, "wb") as f:

        #
        # Header
        #

        f.write(b"MU")

        version = 1

        f.write(
            struct.pack(
                "<I",
                version
            )
        )

        #
        # Materials
        #

        f.write(
            struct.pack(
                "<I",
                len(materials)
            )
        )

        for material in materials:

            write_string(
                f,
                material["name"]
            )

            r, g, b, a = (
                material["base_color"]
            )

            f.write(
                struct.pack(
                    "<ffff",
                    r,
                    g,
                    b,
                    a
                )
            )

            f.write(
                struct.pack(
                    "<f",
                    material["metallic"]
                )
            )

            f.write(
                struct.pack(
                    "<f",
                    material["roughness"]
                )
            )

            texture = (
                material["texture"]
                if material["texture"]
                else ""
            )

            write_string(
                f,
                texture
            )

        #
        # Meshes
        #

        f.write(
            struct.pack(
                "<I",
                len(meshes)
            )
        )

        for mesh in meshes:

            write_string(
                f,
                mesh["name"]
            )

            #
            # Vertices
            #

            vertices = mesh["vertices"]

            f.write(
                struct.pack(
                    "<I",
                    len(vertices)
                )
            )

            for x, y, z in vertices:

                f.write(
                    struct.pack(
                        "<fff",
                        x,
                        y,
                        z
                    )
                )

            #
            # Normals
            #

            normals = mesh["normals"]

            f.write(
                struct.pack(
                    "<I",
                    len(normals)
                )
            )

            for x, y, z in normals:

                f.write(
                    struct.pack(
                        "<fff",
                        x,
                        y,
                        z
                    )
                )

            #
            # UVs
            #

            uvs = mesh["uvs"]

            f.write(
                struct.pack(
                    "<I",
                    len(uvs)
                )
            )

            for u, v in uvs:

                f.write(
                    struct.pack(
                        "<ff",
                        u,
                        v
                    )
                )

            #
            # Triangles
            #

            triangles = mesh["triangles"]

            f.write(
                struct.pack(
                    "<I",
                    len(triangles)
                )
            )

            for a, b, c in triangles:

                f.write(
                    struct.pack(
                        "<III",
                        a,
                        b,
                        c
                    )
                )

    print(
        f"Export completed: {filepath}"
    )
