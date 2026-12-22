"""Exercise the real game loop with SDL's headless display driver."""
import asyncio
import sys
from pathlib import Path

import pygame
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import main as game


@pytest.mark.parametrize("city,level", [
    ("New York City", 1), ("Los Angeles", 2), ("Chicago", 3),
])
@pytest.mark.parametrize("touch", [False, True])
def test_game_loop_places_intersection_and_starts(monkeypatch, city, level, touch):
    monkeypatch.setattr(game, "is_browser_runtime", lambda: touch)
    screen = pygame.display.set_mode((game.WINDOW_WIDTH, game.WINDOW_HEIGHT))
    pygame.event.clear()
    placed = []
    original = game._place_dragging_intersection

    def record_placement(*args, **kwargs):
        result = original(*args, **kwargs)
        if result:
            placed.append(True)
        return result

    monkeypatch.setattr(game, "_place_dragging_intersection", record_placement)
    running = []
    original_controls = game.draw_pause_controls

    def record_controls(*args, **kwargs):
        running.append(args[4])
        return original_controls(*args, **kwargs)

    monkeypatch.setattr(game, "draw_pause_controls", record_controls)

    async def exercise():
        task = asyncio.create_task(game.run_game(screen, city, level))
        async def advance():
            for _ in range(4):
                await asyncio.sleep(0)
        async def down(pos):
            if touch:
                event = pygame.event.Event(pygame.FINGERDOWN, x=pos[0]/800, y=pos[1]/600, finger_id=1, touch_id=1)
            else:
                event = pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1)
            pygame.event.post(event)
            await advance()
        try:
            await advance()
            if level == 1:
                await down((400, 420 if touch else 406))
            await advance()
            assert running and running[-1] is False
            controls = game.get_browser_control_rects() if touch else {
                "palette_toggle": pygame.Rect(20, 278, 160, 44),
                "start": pygame.Rect(130, 20, 100, 40),
                "back": pygame.Rect(20, 20, 100, 40),
            }
            await down(controls["palette_toggle"].center)
            if touch:
                slot = game.get_touch_palette_overlay_slot_rects(slot_count=8)[3]
            else:
                slot = game._palette_slot_rect(pygame.Rect(20, 72, 220, 518), 3, 58, 34)
            await down(slot.center)
            x, y = game.compute_grid_origin(level, 3, game.CELL_SIZE)
            cell = (x + 75, y + 75)
            if touch:
                await down(cell)
            else:
                pygame.event.post(pygame.event.Event(pygame.MOUSEBUTTONUP, pos=cell, button=1))
                await advance()
            assert placed
            await down(controls["start"].center)
            assert running[-1] is True
            await down(controls["back"].center)
            assert await asyncio.wait_for(task, timeout=1) is True
        finally:
            if not task.done():
                task.cancel()
                try:
                    await task
                except asyncio.CancelledError:
                    pass
    asyncio.run(exercise())
