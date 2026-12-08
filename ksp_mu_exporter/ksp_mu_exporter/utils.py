import struct


def write_int(file, value):

    file.write(
        struct.pack(
            "<I",
            value
        )
    )


def write_float(file, value):

    file.write(
        struct.pack(
            "<f",
            value
        )
    )


def write_vector2(file, vec):

    file.write(
        struct.pack(
            "<ff",
            vec[0],
            vec[1]
        )
    )


def write_vector3(file, vec):

    file.write(
        struct.pack(
            "<fff",
            vec[0],
            vec[1],
            vec[2]
        )
    )


def write_vector4(file, vec):

    file.write(
        struct.pack(
            "<ffff",
            vec[0],
            vec[1],
            vec[2],
            vec[3]
        )
    )


def write_color(file, color):

    file.write(
        struct.pack(
            "<ffff",
            color[0],
            color[1],
            color[2],
            color[3]
        )
    )


def write_string(file, text):

    encoded = text.encode(
        "utf-8"
    )

    write_int(
        file,
        len(encoded)
    )

    file.write(encoded)


def write_triangle(file, tri):

    file.write(
        struct.pack(
            "<III",
            tri[0],
            tri[1],
            tri[2]
        )
    )
