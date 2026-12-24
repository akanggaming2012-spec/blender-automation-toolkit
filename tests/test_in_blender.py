"""Run with: blender --background --python tests/test_in_blender.py"""
import os
import sys

# Allow running this script from a repository checkout.
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import bpy
import blender_automation_toolkit as bat


def run_tests():
    scene = bpy.context.scene

    bat.configure_vertical_video(scene)
    assert scene.render.resolution_x == 1080
    assert scene.render.resolution_y == 1920
    assert scene.render.resolution_percentage == 100
    assert scene.render.fps == 30
    assert scene.render.fps_base == 1.0

    # A newly created default scene may not have an active camera.
    scene.camera = None
    issues = bat.validate_scene(scene)
    assert any("camera" in issue.lower() for issue in issues)

    camera_data = bpy.data.cameras.new("BAT_TestCamera")
    camera_obj = bpy.data.objects.new("BAT_TestCamera", camera_data)
    scene.collection.objects.link(camera_obj)
    scene.camera = camera_obj
    assert not any("camera" in issue.lower() for issue in bat.validate_scene(scene))

    try:
        bat.configure_vertical_video(scene, width=0)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid width should raise ValueError.")

    print("Blender Automation Toolkit smoke tests passed.")


if __name__ == "__main__":
    run_tests()
