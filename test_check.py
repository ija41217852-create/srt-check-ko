import unittest
from check import inspect


def cue(a, b, text='가'):
    return f'1\n00:00:0{a},000 --> 00:00:0{b},000\n{text}\n\n'


class Tests(unittest.TestCase):
    def test_boundary(self):
        self.assertEqual(list(inspect(cue(0, 1) + cue(1, 2))), [])

    def test_nested(self):
        self.assertEqual(len(list(inspect(cue(0, 6)+cue(1, 2)+cue(3, 4)))), 2)

    def test_unicode(self):
        self.assertEqual(list(inspect('\ufeff'+cue(0, 1, '<i>가</i>').replace('\n','\r\n'), 1)), [])

    def test_errors(self):
        for data, code in [('', 'EMPTY'), ('x', 'FORMAT'), (cue(2, 1), 'TIME'),
                           (cue(0, 1, ''), 'TEXT'), (cue(0, 1, '가'*13), 'SPEED'),
                           (cue(3, 4)+cue(0, 1), 'ORDER')]:
            self.assertIn(code, next(inspect(data)))
