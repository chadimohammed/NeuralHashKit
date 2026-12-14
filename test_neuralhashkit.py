# test_neuralhashkit.py
"""
Tests for NeuralHashKit module.
"""

import unittest
from neuralhashkit import NeuralHashKit

class TestNeuralHashKit(unittest.TestCase):
    """Test cases for NeuralHashKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralHashKit()
        self.assertIsInstance(instance, NeuralHashKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralHashKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
