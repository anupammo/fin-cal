"""Helpers shared by the wish page data files (wishes_data/*.py)."""
YEAR = 2027


def sip_fv(m, r, yrs):
    """Future value of a monthly SIP of m at r% a year for yrs years (start-of-month deposits)."""
    i = r / 1200; n = yrs * 12
    return m * ((1 + i) ** n - 1) / i * (1 + i)


def inr(x):
    """Indian digit grouping with Western digits: 1234567 -> '₹12,34,567'."""
    s = str(int(round(x)))
    if len(s) <= 3: return '₹' + s
    head, tail = s[:-3], s[-3:]
    parts = []
    while len(head) > 2: parts.insert(0, head[-2:]); head = head[:-2]
    if head: parts.insert(0, head)
    return '₹' + ','.join(parts) + ',' + tail
