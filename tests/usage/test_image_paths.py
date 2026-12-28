from pathlib import Path
from typing import get_args, get_type_hints

import pygame
import pytest

from src.pygamepopup import configuration
from src.pygamepopup.components import Button, DynamicButton, Image, ImageButton, InfoBox


@pytest.mark.parametrize(
    "api",
    [
        Button.__init__,
        Button.render_sprite,
        DynamicButton.__init__,
        Image.__init__,
        ImageButton.__init__,
        ImageButton.render_sprite,
        InfoBox.__init__,
        configuration.set_button_background,
        configuration.set_dynamic_button_background,
        configuration.set_info_box_background,
    ],
    ids=lambda api: api.__qualname__,
)
def test_image_paths_accept_strings_and_paths(api):
    for name, annotation in get_type_hints(api).items():
        if name.endswith("_path"):
            assert {str, Path} <= set(get_args(annotation)), name


@pytest.mark.parametrize("path_type", [str, Path])
def test_load_image_and_background(tmp_path, path_type):
    path = tmp_path / "custom image.png"
    sprite = pygame.Surface((8, 8))
    sprite.fill("red")
    pygame.image.save(sprite, str(path))

    image = Image(path_type(path), size=(20, 20))
    assert image.content.get_at((10, 10)) == pygame.Color("red")

    button = Button(
        background_path=path_type(path), background_hover_path=path_type(path)
    )
    assert button.sprite.get_at((0, 0)) == pygame.Color("red")
    assert button.sprite_hover.get_at((0, 0)) == pygame.Color("red")
