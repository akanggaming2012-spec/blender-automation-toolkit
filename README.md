# Blender Automation Toolkit

A lightweight Blender automation toolkit for simplifying vertical video production, render configuration, and scene validation.

> **Status:** Early development (v0.1.0). This is a small, practical starter add-on. Please test it on a copy of your project before using it in production.

## Features in v0.1.0

- Configure portrait output (default: 1080 × 1920).
- Set frame rate (default: 30 FPS).
- Set render percentage to 100%.
- Validate common scene settings:
  - An active camera is assigned.
  - Render dimensions are valid and portrait-oriented.
  - Frame rate is positive.
  - Render percentage is 100%.
- Access the tools from the 3D Viewport sidebar.

## Compatibility

- Blender 4.2 and newer (intended).
- Python code is provided as a single-file Blender add-on.

Compatibility is declared in the add-on metadata. Runtime testing across Blender versions is still needed; please report any issues with your Blender version and operating system.

## Installation

1. Download `blender_automation_toolkit.py` from this repository.
2. Open Blender.
3. Open **Edit → Preferences → Get Extensions** or the add-on installation area available in your Blender version.
4. Use **Install from Disk** (wording may vary) and select the downloaded Python file.
5. Enable **Blender Automation Toolkit** if it is not enabled automatically.
6. Open the 3D Viewport and press **N** to show the sidebar.
7. Select the **Automation** tab.

If your Blender version uses the Extensions workflow, install the file using the compatible add-on installation option for that version.

## Usage

### Configure a vertical video

1. Open the **Automation** tab in the 3D Viewport sidebar.
2. Click **Set Up Vertical Video**.
3. The active scene is configured to 1080 × 1920, 30 FPS, and 100% render scale.

The helper function can also be called from another Blender Python script:

```python
import blender_automation_toolkit as bat

bat.configure_vertical_video(
    bpy.context.scene,
    width=1080,
    height=1920,
    fps=30,
)
```

### Validate a scene

Click **Validate Scene** in the Automation tab. Blender reports warnings for common setup issues. The validator does not render, change the render engine, or save/overwrite your project.

## Run tests

Run the smoke tests using Blender's bundled Python environment:

```bash
blender --background --python tests/test_in_blender.py
```

Replace `blender` with the path to your Blender executable if it is not on your PATH.

## Project structure

```text
blender-automation-toolkit/
├── blender_automation_toolkit.py
├── tests/
│   └── test_in_blender.py
├── README.md
├── LICENSE
├── CONTRIBUTING.md
└── .gitignore
```

## Roadmap

- [x] v0.1.0 — Basic vertical-video setup and scene validator.
- [ ] v0.2.0 — Batch scene configuration.
- [ ] v0.3.0 — Render output manager.
- [ ] v0.4.0 — Asset checker.
- [ ] v0.5.0 — Automated production workflow.
- [ ] v1.0.0 — Stable public release.

## Contributing

Bug reports, suggestions, and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
