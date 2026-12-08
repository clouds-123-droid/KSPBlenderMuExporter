import bpy


def get_material_data(material):

    material_data = {
        "name": material.name,
        "base_color": (1.0, 1.0, 1.0, 1.0),
        "metallic": 0.0,
        "roughness": 0.5,
        "texture": None
    }

    if not material.use_nodes:
        return material_data

    nodes = material.node_tree.nodes

    principled = None

    for node in nodes:

        if node.type == 'BSDF_PRINCIPLED':
            principled = node
            break

    if principled:

        material_data["base_color"] = (
            principled.inputs["Base Color"]
            .default_value[:]
        )

        material_data["metallic"] = (
            principled.inputs["Metallic"]
            .default_value
        )

        material_data["roughness"] = (
            principled.inputs["Roughness"]
            .default_value
        )

        color_input = principled.inputs["Base Color"]

        if color_input.is_linked:

            image_node = color_input.links[0].from_node

            if image_node.type == 'TEX_IMAGE':

                if image_node.image:

                    material_data["texture"] = (
                        image_node.image.name
                    )

    return material_data


def get_all_materials():

    materials = []

    for material in bpy.data.materials:

        materials.append(
            get_material_data(material)
        )

    return materials
