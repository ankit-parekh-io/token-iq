from main import *
import unittest
class Checks(unittest.TestCase):
    def test_quality(self):
        pairs=run(Store('test'))['pairs']
        self.assertEqual(len(pairs),12)
        self.assertTrue(all(r['selective']['tokens']<r['full']['tokens'] for r in pairs))
    def test_inventory(self):
        self.assertTrue(inventory(dict(quantity=2,stock=2),None)['ready'])
    def test_hold(self):
        self.assertEqual(dispatch(dict(priority=True),dict(ready=False))['route'],'Hold')
    def test_reads(self):
        s=Store('test');run(s)
        self.assertEqual(sum(x['op']=='read' for x in s.log),36)
