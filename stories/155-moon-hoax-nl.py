"""Dutch version: same scenes as 155-moon-hoax."""
import importlib.util, pathlib
_p = pathlib.Path(__file__).with_name("155-moon-hoax.py")
_s = importlib.util.spec_from_file_location("base_scenes", _p)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCENES = _m.SCENES
