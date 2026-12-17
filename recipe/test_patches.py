"""Check that the features our patches add are in the built package."""

import sys
import tempfile
from pathlib import Path

from menuinst.api import _is_legacy_metadata
from menuinst.platforms.base import Menu, MenuItem
from menuinst.platforms.linux import LinuxMenu, LinuxMenuItem

item = {
    "name": {
        "target_environment_is_base": "App",
        "target_environment_is_not_base": "App ({{ ENV_NAME }})",
    },
    "command": {
        "target_environment_is_base": ["app"],
        "target_environment_is_not_base": ["app", "--env", "{{ ENV_NAME }}"],
    },
    "activate": False,
    "platforms": {"linux": {"MimeType": ["application/x-app"]}},
}

with tempfile.TemporaryDirectory() as root:
    root = Path(root)
    env = root / "envs" / "myenv"
    (root / "conda-meta").mkdir()
    env.mkdir(parents=True)

    # 334: both settings follow the environment
    base = MenuItem(Menu("Menu", root, root), item)
    assert base.metadata["name"] == "App"
    assert base.metadata["command"] == ["app"]
    # 538: a conda installed in myenv passes myenv as its own base prefix
    for base_prefix in (root, env):
        menu = Menu("Menu", env, base_prefix)
        assert menu.env_name == "myenv"
        assert MenuItem(menu, item).metadata["name"] == "App ({{ ENV_NAME }})"
        # 333: placeholders are also filled in inside lists
        command = MenuItem(menu, item).metadata["command"]
        assert menu.render(command) == ["app", "--env", "myenv"]

    # 536: the opened file reaches the command
    if sys.platform.startswith("linux"):
        linux = LinuxMenuItem(LinuxMenu("Menu", str(env), str(root)), item)
        assert linux._field_code() == "%f"
        command = linux._command(linux._field_code())
        assert '"$@"' in command and command.endswith(" %f"), command

# schemaless-documents: a v2 document without $schema is not a v1 document
assert not _is_legacy_metadata({"menu_name": "Menu", "menu_items": [item]})
assert _is_legacy_metadata({"menu_name": "Menu", "menu_items": [{"name": "App"}]})
