sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))


import importlib

def test_app_imports():
    mod = importlib.import_module("app")
    assert hasattr(mod, "app")
