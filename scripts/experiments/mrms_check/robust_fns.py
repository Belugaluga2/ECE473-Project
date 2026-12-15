import numpy as np
from common import payout


def _ratio(t, h):
    v = np.var(h)
    return np.cov(h, t, bias=True)[0, 1] / v if v > 0 else 0.0


def loyo_site_resid(d, src, intercept=False, cov=0.9):
    """Per-site hedge ratio fitted on the other years, applied to the held-out year."""
    t, h, y, s = payout(d.target, cov), payout(d[src], cov), d.year.to_numpy(), d.site.to_numpy()
    r = np.empty(len(d))
    for ss in np.unique(s):
        for yy in np.unique(y[s == ss]):
            te = (s == ss) & (y == yy); tr = (s == ss) & (y != yy)
            b = _ratio(t[tr], h[tr]); a = (t[tr].mean() - b * h[tr].mean()) if intercept else 0.0
            r[te] = t[te] - a - b * h[te]
    return r
