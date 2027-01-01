Canvas API
==========

These are the classes that make up the rendercanvasdawn API:

* The :class:`~rendercanvasdawn.BaseRenderCanvas` represents the main API.
* The :class:`~rendercanvasdawn.BaseLoop` provides functionality to work with the event-loop in a generic way.
* The :class:`~rendercanvasdawn.EventType` enum specifies the types of events for :func:`canvas.add_event_handler() <rendercanvasdawn.BaseRenderCanvas.add_event_handler>`.
* The :class:`~rendercanvasdawn.UpdateMode` enum specifies the scheduler behaviour for  :func:`canvas.set_update_mode() <rendercanvasdawn.BaseRenderCanvas.set_update_mode>`.
* The :class:`~rendercanvasdawn.CursorShape` enum specifies the cursor shapes for :func:`canvas.set_cursor() <rendercanvasdawn.BaseRenderCanvas.set_cursor>`.

.. autoclass:: rendercanvasdawn.BaseRenderCanvas
    :members:
    :member-order: bysource

.. autoclass:: rendercanvasdawn.BaseLoop
    :members:
    :member-order: bysource

.. autoclass:: rendercanvasdawn.EventType
    :members:
    :member-order: bysource

.. autoclass:: rendercanvasdawn.UpdateMode
    :members:
    :member-order: bysource

.. autoclass:: rendercanvasdawn.CursorShape
    :members:
    :member-order: bysource
