# test_blockvaultengine.py
"""
Tests for BlockVaultEngine module.
"""

import unittest
from blockvaultengine import BlockVaultEngine

class TestBlockVaultEngine(unittest.TestCase):
    """Test cases for BlockVaultEngine class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockVaultEngine()
        self.assertIsInstance(instance, BlockVaultEngine)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockVaultEngine()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
