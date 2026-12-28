# test_opalobservatory.py
"""
Tests for opal-observatory module.
"""

import unittest
from opalobservatory import opal-observatory

class Testopal-observatory(unittest.TestCase):
    """Test cases for opal-observatory class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = opal-observatory()
        self.assertIsInstance(instance, opal-observatory)
        
    def test_run_method(self):
        """Test the run method."""
        instance = opal-observatory()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
