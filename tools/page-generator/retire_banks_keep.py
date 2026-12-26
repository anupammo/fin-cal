"""Bank pages that stay indexed (shared by p_bankhub.py and retire_banks.py)."""
KEEP = {('en', b, p) for b in ('sbi', 'pnb', 'bob', 'boi', 'ubi') for p in ('fd', 'rd', 'sb')} | \
       {('hi', 'sbi', 'fd'), ('hi', 'sbi', 'rd'), ('hi', 'sbi', 'sb'), ('hi', 'pnb', 'rd')}
