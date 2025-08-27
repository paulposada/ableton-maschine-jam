# uncompyle6 version 3.5.0
# Python bytecode 2.7 (62211)
# Decompiled from: Python 2.7.5 (default, Jun 20 2023, 11:36:40) 
# [GCC 4.8.5 20150623 (Red Hat 4.8.5-44)]
# Embedded file name: C:\ProgramData\Ableton\Live 10 Suite\Resources\MIDI Remote Scripts\Maschine_JAM\JamSceneComponent.py
# Compiled at: 2018-03-22 03:20:59
from _Framework.SceneComponent import SceneComponent
from _Framework.Util import nop
from JamClipSlotComponent import JamClipSlotComponent

class JamSceneComponent(SceneComponent):
    """
    Special Scene Component for Maschine
    """
    clip_slot_component_type = JamClipSlotComponent

    def __init__(self, num_slots=0, tracks_to_use_callback=nop, *a, **k):
        super(JamSceneComponent, self).__init__(num_slots, tracks_to_use_callback, *a, **k)