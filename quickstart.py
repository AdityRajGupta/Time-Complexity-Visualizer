#!/usr/bin/env python3
"""
Quick start script for the Time Complexity Visualizer
Run this to quickly test the visualizer
"""

import sys
import os

def main():
    print("=" * 70)
    print(" 🚀 TIME COMPLEXITY VISUALIZER - QUICK START")
    print("=" * 70)
    
    print("\n📋 Available Options:")
    print("1. Run full analysis (all 5 algorithms)")
    print("2. Run quick demo (linear search only)")
    print("3. Install dependencies")
    print("4. Run Java visualizer")
    print("0. Exit")
    
    choice = input("\nEnter your choice (0-4): ").strip()
    
    if choice == "1":
        print("\n🔄 Running full analysis...")
        os.system("python \"Algorithm time complexiety visualizer.py\"")
    elif choice == "2":
        print("\n🔄 Running quick demo...")
        from algorithm_time_complexity_visualizer import time_complexity_visualizer, linear_search
        time_complexity_visualizer(linear_search, 100, 2000, 200, num_trials=2)
    elif choice == "3":
        print("\n📦 Installing dependencies...")
        os.system("pip install -r requirements.txt")
        print("✅ Dependencies installed!")
    elif choice == "4":
        print("\n🎨 Launching Java visualizer...")
        os.system("javac AlgorithmVisualizer.java && java AlgorithmVisualizer")
    elif choice == "0":
        print("\n👋 Goodbye!")
        sys.exit(0)
    else:
        print("\n❌ Invalid choice!")
    
    input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
