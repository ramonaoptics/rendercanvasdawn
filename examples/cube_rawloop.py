"""
Cube raw loop
-------------

Run a wgpu example on the glfw backend, and the raw loop.
"""

from rendercanvasdawn.glfw import RenderCanvas
from rendercanvasdawn.raw import loop
from rendercanvasdawn.utils.cube import setup_drawing_sync


RenderCanvas.select_loop(loop)

canvas = RenderCanvas(
    title="The wgpu cube on $backend with $loop", update_mode="continuous"
)
draw_frame = setup_drawing_sync(canvas)
canvas.request_draw(draw_frame)


if __name__ == "__main__":
    loop.run()
