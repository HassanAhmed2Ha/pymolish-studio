"""
A module that was deleted from the source is not installed again (4.106.10).
setuptools copies modules into build/ and never removes one: pmg_qt had two
modules for weeks that the source no longer had, and a test or a plugin that
imported them passed here and nowhere else.
"""

import os

import pytest

SOURCE = os.path.join(os.path.dirname(__file__), "..", "..", "..", "modules")


def modules(root):
    found = set()
    for folder, folders, files in os.walk(root):
        if "pymol_path" in folders:
            folders.remove("pymol_path")  # data, examples and their scripts
        found.update(
            os.path.relpath(os.path.join(folder, name), root)
            for name in files
            if name.endswith(".py")
        )
    return found


@pytest.mark.parametrize("name", ["pymol", "pmg_qt", "chempy", "pymol2"])
def test_no_module_without_a_source(name):
    source = os.path.join(SOURCE, name)
    if not os.path.isdir(source):
        pytest.skip("no source tree next to the tests")
    installed = os.path.dirname(__import__(name).__file__)
    assert modules(installed) - modules(source) == set()
