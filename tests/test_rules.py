import unittest
from fractions import Fraction
from core.calculations import Topic, Volunteer, summarize, percent


class Rules(unittest.TestCase):
    def test_t03(self):
        s = summarize([Volunteer((Topic(120,180), Topic(240,120), Topic(600,120)))])
        self.assertEqual((s['actual'], s['credit'], s['deficit']), (420,360,600))
        self.assertEqual(percent(s['people']), '37,5 %')

    def test_t04(self):
        people = [Volunteer((Topic(h*60, h*p*60//100),))
                  for n,h,p in [(5,100,90),(10,200,60),(20,300,30)] for _ in range(n)]
        s = summarize(people)
        self.assertEqual((percent(s['people']), percent(s['hours']), s['deficit']),
                         ('47,1 %', '40,6 %', 5050*60))

    def test_t08(self):
        a = Volunteer((Topic(100,45),), qualification='older')
        self.assertEqual(percent(a.progress), '45,0 %')
        s = summarize([a, Volunteer((Topic(1,1),), active=False)])
        self.assertEqual((s['people'], s['hours'], s['quota']), (None,None,1))
        self.assertEqual((s['known_active'], s['actual']), (45,0))

    def test_missing(self):
        self.assertIsNone(summarize([])['quota'])
        self.assertIsNone(Volunteer(()).progress)
        self.assertIsNone(Volunteer((Topic(1,None), Topic(1,0))).progress)
        self.assertEqual(Volunteer((Topic(1,0),)).progress, 0)
        for args in [(0,0), (1,-1), (1,1.5)]:
            with self.assertRaises(ValueError):
                Topic(*args)

    def test_rounding(self):
        for d,expected in enumerate(['99 %','99,9 %','99,99 %']):
            self.assertEqual(percent(Fraction(999999,1000000),d), expected)
        self.assertEqual(percent(Fraction(1,8),0), '13 %')
