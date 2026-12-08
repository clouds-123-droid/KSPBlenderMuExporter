# Blender KSP MU Exporter

Experimental Blender addon for exporting Kerbal Space Program .mu files.

Currently tested only with Blender 5.3.0.

## Overview

Blender KSP MU Exporter is an open-source project that aims to provide a native Blender workflow for exporting Kerbal Space Program model files without relying on Unity or PartTools.

The long-term goal is to support direct export of KSP-compatible MU models from Blender.

## Current Status

Project Status: Early Development

Current Version: 0.1.0

The addon can currently:

- Register inside Blender
- Add an export entry to the File → Export menu
- Read mesh data
- Read material data
- Generate an experimental MU file
- Export basic geometry information

The addon does not yet generate official KSP-compatible MU files.

## Features

### Implemented

- Blender addon registration
- Export operator
- Binary file writer
- Mesh extraction
- Material extraction
- UV extraction
- Triangle export
- Vertex export
- Normal export

### Planned

- KSP-compatible MU format
- Texture export
- Collider export
- Transform hierarchy export
- Attach node export
- Animation export
- Bone support
- Skinning support
- Shader support
- Configuration generation

## Installation

1. Download the repository.
2. Create a ZIP package containing the addon folder.
3. Open Blender.
4. Go to Edit → Preferences.
5. Open the Add-ons tab.
6. Click Install.
7. Select the ZIP file.
8. Enable the addon.

## Usage

1. Open Blender.
2. Create or import a model.
3. Click File.
4. Click Export.
5. Select Kerbal Space Program (.mu).
6. Choose a filename.
7. Export the file.

## Project Structure

ksp_mu_exporter/

__init__.py

exporter.py

mesh_export.py

material_export.py

mu_writer.py

utils.py

## Development Goals

The primary objective of the project is to remove Unity from the workflow.

Typical workflow:

Blender → FBX → Unity → PartTools → MU

Target workflow:

Blender → MU

## Known Limitations

- Experimental exporter
- Not fully KSP compatible
- No animation support
- No collider support
- No shader support
- No transform hierarchy export
- No PartTools replacement
- No texture copying

## Roadmap

Version 0.1

- Basic addon
- Basic exporter

Version 0.2

- Improved binary structure
- Better error handling

Version 0.3

- Material improvements
- Texture detection

Version 0.4

- Transform hierarchy

Version 0.5

- Collider support

Version 0.6

- Animation support

Version 0.7

- KSP integration testing

Version 0.8

- KSP compatibility improvements

Version 0.9

- Documentation

Version 1.0

- Stable release

## Contributing

Contributions are welcome.

Bug reports, testing, documentation improvements, and code contributions help improve the project.

## License

MIT License

## Author

KeremCitak (clouds-123-droid)

## Acknowledgements

Kerbal Space Program

Blender Foundation

The KSP modding community
