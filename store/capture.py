"""Capture the title, start menu, and gameplay using the pinned game."""

import os
import sys
from pathlib import Path

output = Path(sys.argv[1]).resolve()
import gizlet
import pygame
from tuxemon.client import LocalPygameClient
from tuxemon.database.runtime import db
from tuxemon.launcher import GameLauncher
from tuxemon.session import local_session

draw = LocalPygameClient.draw
scenes = {"IntroState": ("title", 20), "StartState": ("menu", 40), "WorldState": ("world", 24)}
frames = {}
captured = set()


def capture(client):
    draw(client)
    state = client.state_manager.current_state
    if state is None or state.name not in scenes or state.name in captured:
        return
    filename, delay = scenes[state.name]
    frames[state.name] = frames.get(state.name, 0) + 1
    if frames[state.name] < delay:
        return
    frame = pygame.display.get_surface().subsurface((0, 0, 640, 480))
    pygame.image.save(frame, output / f"{filename}.png")
    captured.add(state.name)
    if state.name == "WorldState":
        pygame.event.post(pygame.event.Event(pygame.QUIT))
    elif state.name == "StartState":
        meta = db.mod_metadata.get_mod_metadata("tuxemon").model_copy(
            update={"starting_map": "cotton_town.tmx", "starting_position": (12, 13)}
        )
        GameLauncher(client).launch(local_session, meta, remove_states=["StartState"])
    else:
        pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN))
        pygame.time.set_timer(pygame.event.Event(pygame.KEYUP, key=pygame.K_RETURN), 70, 1)


LocalPygameClient.draw = capture
gizlet.main()
assert len(captured) == len(scenes), captured
