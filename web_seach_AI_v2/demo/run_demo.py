#!/usr/bin/env python3
"""
Main runner script for the Multi-Round AI Search Assistant Demo.
This script properly sets up import paths and starts the demo.
"""

import sys
import os

# Add src directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(current_dir, 'src')
sys.path.insert(0, src_dir)

# Import and run the demo
try:
    from demo import main
    if __name__ == "__main__":
        main()
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("Please ensure all dependencies are installed and the project structure is correct.")
    sys.exit(1)
