"""Small HTML helpers for the regional content modules."""
I = '                    '


def h(t): return f'{I}<h2>{t}</h2>\n'
def p(*ts): return ''.join(f'{I}<p>{t}</p>\n' for t in ts)
def ul(items): return f'{I}<ul>\n' + ''.join(f'{I}    <li>{t}</li>\n' for t in items) + f'{I}</ul>\n'
def ol(items): return f'{I}<ol>\n' + ''.join(f'{I}    <li>{t}</li>\n' for t in items) + f'{I}</ol>\n'
