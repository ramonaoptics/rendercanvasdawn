"""
Cube wx
-------

Run a wgpu example on the wx backend.
"""

from rendercanvasdawn.wx import RenderCanvas, loop

from rendercanvasdawn.utils.cube import setup_drawing_sync


canvas = RenderCanvas(
    title="The wgpu cube example on $backend", update_mode="continuous"
)
draw_frame = setup_drawing_sync(canvas)
canvas.request_draw(draw_frame)


if __name__ == "__main__":
    loop.run()
