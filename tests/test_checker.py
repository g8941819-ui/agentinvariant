import unittest
from agentinvariant import check
class Tests(unittest.TestCase):
    def test_pass(self): self.assertEqual(check([{'tool':'read'}], {'required':['read']}), [])
    def test_missing(self): self.assertTrue(check([], {'required':['read']}))
    def test_forbidden(self): self.assertTrue(check([{'tool':'delete'}], {'forbidden':['delete']}))
    def test_approval(self):
        p={'before':[{'prior':'approve','action':'send'}]}
        self.assertTrue(check([{'tool':'send'}],p))
        self.assertTrue(check([{'tool':'approve','success':False},{'tool':'send'}],p))
        self.assertFalse(check([{'tool':'approve','success':True},{'tool':'send'}],p))
    def test_limit(self): self.assertTrue(check([{'tool':'read'}]*3, {'max_calls':{'read':2}}))
    def test_invalid(self):
        with self.assertRaises(ValueError): check([{}],{})
    def test_unknown_policy(self):
        with self.assertRaises(ValueError): check([],{'typo':[]})
