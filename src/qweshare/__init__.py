__all__ = ["share", "__version__"]

__version__ = "0.1.1"

from .core import share
import importlib
api = importlib.import_module('.stock.api', __name__)
try:
    _public = list(api.__all__)
except AttributeError:
    _public = [n for n in dir(api) if not n.startswith('_')]
for _name in _public:
    if _name not in globals():
        globals()[_name] = getattr(api, _name)
__all__ = sorted(set(__all__) | set(_public))