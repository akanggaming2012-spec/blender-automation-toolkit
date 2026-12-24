"""Blender Automation Toolkit: small helpers for vertical-video scene setup.

Copyright (c) 2026 Blender Automation Toolkit contributors
Licensed under the MIT License. See LICENSE.
"""
bl_info = {
    "name": "Blender Automation Toolkit",
    "author": "Blender Automation Toolkit contributors",
    "version": (0, 1, 0),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar > Automation",
    "description": "Configure and validate scenes for vertical video production",
    "category": "3D View",
}

import bpy


def configure_vertical_video(scene, width=1080, height=1920, fps=30):
    """Apply standard portrait-video output settings to a scene."""
    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive integers.")
    if fps <= 0:
        raise ValueError("FPS must be a positive number.")

    render = scene.render
    render.resolution_x = int(width)
    render.resolution_y = int(height)
    render.resolution_percentage = 100
    render.fps = int(fps)
    render.fps_base = 1.0


def validate_scene(scene):
    """Return a list of human-readable scene configuration warnings."""
    issues = []
    render = scene.render

    if scene.camera is None:
        issues.append("No active camera is assigned.")
    if render.resolution_x <= 0 or render.resolution_y <= 0:
        issues.append("Render resolution must be greater than zero.")
    elif render.resolution_x <= render.resolution_y:
        pass
    else:
        issues.append("Render resolution is landscape; portrait is expected.")
    if render.fps <= 0 or render.fps_base <= 0:
        issues.append("Frame rate must be greater than zero.")
    if render.resolution_percentage != 100:
        issues.append("Render percentage is not 100%.")

    return issues


class BAT_OT_setup_vertical_video(bpy.types.Operator):
    """Set the active scene to a standard 1080x1920, 30 FPS portrait format."""
    bl_idname = "bat.setup_vertical_video"
    bl_label = "Set Up Vertical Video"
    bl_options = {"REGISTER", "UNDO"}

    width: bpy.props.IntProperty(name="Width", default=1080, min=1)
    height: bpy.props.IntProperty(name="Height", default=1920, min=1)
    fps: bpy.props.IntProperty(name="Frame Rate", default=30, min=1)

    def execute(self, context):
        try:
            configure_vertical_video(
                context.scene, self.width, self.height, self.fps
            )
        except ValueError as exc:
            self.report({"ERROR"}, str(exc))
            return {"CANCELLED"}

        self.report(
            {"INFO"},
            f"Portrait output set to {self.width}x{self.height} at {self.fps} FPS.",
        )
        return {"FINISHED"}


class BAT_OT_validate_scene(bpy.types.Operator):
    """Check the active scene for common vertical-video setup issues."""
    bl_idname = "bat.validate_scene"
    bl_label = "Validate Scene"
    bl_options = {"REGISTER"}

    def execute(self, context):
        issues = validate_scene(context.scene)
        if issues:
            for issue in issues:
                self.report({"WARNING"}, issue)
            self.report({"WARNING"}, f"Validation found {len(issues)} issue(s).")
        else:
            self.report({"INFO"}, "Scene validation passed.")
        return {"FINISHED"}


class BAT_PT_main_panel(bpy.types.Panel):
    bl_label = "Blender Automation Toolkit"
    bl_idname = "BAT_PT_main_panel"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Automation"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Vertical Video")
        layout.operator("bat.setup_vertical_video", icon="FILE_MOVIE")
        layout.separator()
        layout.label(text="Scene Checks")
        layout.operator("bat.validate_scene", icon="CHECKMARK")


CLASSES = (
    BAT_OT_setup_vertical_video,
    BAT_OT_validate_scene,
    BAT_PT_main_panel,
)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
