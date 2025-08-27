import importlib

def test_app_imports():
    mod = importlib.import_module("app")
    assert hasattr(mod, "app")
