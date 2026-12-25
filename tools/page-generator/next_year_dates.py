"""Yearly refresh helper: prints next year's date for every wish occasion.
Fixed-date and weekday-rule occasions are computed; lunar/solar and moon-sighting ones are listed
for a manual check (two sources + a regional calendar, see docs/WISHES-YEARLY.md).
Usage: python3 next_year_dates.py 2028"""
import calendar, datetime, sys
import p_wishes as W

FIXED = {'new-year-wishes': (1, 1), 'netaji-jayanti-wishes': (1, 23), 'national-girl-child-day-wishes': (1, 24),
         'republic-day-wishes': (1, 26), 'valentines-day-wishes': (2, 14), 'womens-day-wishes': (3, 8),
         'new-financial-year-wishes': (4, 1), 'ambedkar-jayanti-wishes': (4, 14), 'yoga-day-wishes': (6, 21),
         'independence-day-wishes': (8, 15), 'teachers-day-wishes': (9, 5), 'gandhi-jayanti-wishes': (10, 2),
         'world-savings-day-wishes': (10, 30), 'childrens-day-wishes': (11, 14), 'christmas-wishes': (12, 25)}
NTH_SUNDAY = {'mothers-day-wishes': (5, 2), 'fathers-day-wishes': (6, 3), 'friendship-day-wishes': (8, 1)}
NEAR_FIXED = {'lohri-wishes': '13 Jan (sometimes 14)', 'makar-sankranti-wishes': '14 Jan (sometimes 15)',
              'pongal-wishes': '14 or 15 Jan', 'baisakhi-wishes': '13 or 14 Apr', 'bohag-bihu-wishes': '14 or 15 Apr',
              'poila-baisakh-wishes': '14 or 15 Apr (West Bengal)', 'rabindra-jayanti-wishes': '25 Boishakh, about 8 or 9 May'}
MOON = {'eid-ul-fitr-wishes', 'bakrid-wishes'}


def nth_sunday(y, m, n):
    d = datetime.date(y, m, 1); d += datetime.timedelta(days=(6 - d.weekday()) % 7)
    return d + datetime.timedelta(weeks=n - 1)


def easter(y):  # Anonymous Gregorian algorithm
    a, b, c = y % 19, y // 100, y % 100; d, e = b // 4, b % 4; f = (b + 8) // 25; g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30; i, k = c // 4, c % 4; l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451; mo = (h + l - 7 * m + 114) // 31; da = ((h + l - 7 * m + 114) % 31) + 1
    return datetime.date(y, mo, da)


if __name__ == '__main__':
    y = int(sys.argv[1]) if len(sys.argv) > 1 else datetime.date.today().year + 1
    print(f'Wish occasion dates for {y}\n')
    for o in sorted(W.O.values(), key=lambda o: o['iso'][5:]):
        s = o['slug']; cur = o['iso']
        if s in FIXED: d = datetime.date(y, *FIXED[s]); out = f'{d}  {calendar.day_name[d.weekday()]}  (fixed)'
        elif s in NTH_SUNDAY: d = nth_sunday(y, *NTH_SUNDAY[s]); out = f'{d}  Sunday  (weekday rule)'
        elif s == 'easter-wishes': d = easter(y); out = f'{d}  Sunday  (computed Western Easter; still confirm)'
        elif s in NEAR_FIXED: out = f'CHECK: usually {NEAR_FIXED[s]}'
        elif s in MOON: out = 'CHECK: depends on the moon sighting; keep the "expected" caveat'
        else: out = 'CHECK: lunar date; confirm with two panchang sources'
        print(f'{s:34} now {cur}  →  {out}')
