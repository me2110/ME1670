# The callout engine lives in src/tutorial_kit/kit.py. This shim keeps `from kit import shot` working here.
import os, importlib.util
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', 'tutorial_kit', 'kit.py')
_s = importlib.util.spec_from_file_location('tutorial_kit_kit', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
