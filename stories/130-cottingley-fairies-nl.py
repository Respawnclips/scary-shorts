"""Dutch version: same scenes as 130-cottingley-fairies."""
import importlib.util, pathlib
_p = pathlib.Path(__file__).with_name("130-cottingley-fairies.py")
_s = importlib.util.spec_from_file_location("base_scenes", _p)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCENES = _m.SCENES
