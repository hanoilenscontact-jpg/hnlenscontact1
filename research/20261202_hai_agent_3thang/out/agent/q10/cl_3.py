import numpy as np
from importlib import util as _u
import os as _os

_s = _u.spec_from_file_location("cl1", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "cl_1.py"))
_m = _u.module_from_spec(_s); _s.loader.exec_module(_m)


def select(D, t):
    """Loc xu huong thi truong: ro deu duoi trung binh 100 phien VA giam 20 phien -> dung ngoai (tra rong = tien mat); nguoc lai dung cl_1."""
    ix = D["index"][: t + 1]
    ma = np.nanmean(ix[max(0, t - 99):])
    if ix[t] < ma and ix[t] < ix[max(0, t - 20)]:
        return []
    return _m.select(D, t)
