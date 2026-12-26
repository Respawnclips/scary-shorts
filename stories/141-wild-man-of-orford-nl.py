"""Dutch version: same scenes as 141-wild-man-of-orford."""
import importlib.util, pathlib
_p = pathlib.Path(__file__).with_name("141-wild-man-of-orford.py")
_s = importlib.util.spec_from_file_location("base_scenes", _p)
_m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
SCENES = _m.SCENES
