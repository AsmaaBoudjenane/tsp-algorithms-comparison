
"""
Main entry point for TSP Algorithm Comparison
"""

from experiments.demo import main_demo
from experiments.scalability import experiment_city_count

def main():
    """Main function to run TSP demonstrations and experiments"""
    print("TSP Algorithm Comparison")
    print("=" * 50)
    print("1. Run main demo")
    print("2. Run scalability experiment")
    print("3. Run both")
    
    choice = input("\nEnter your choice (1-3): ").strip()
    
    if choice == "1":
        main_demo()
    elif choice == "2":
        experiment_city_count()
    elif choice == "3":
        main_demo()
        print("\n" + "="*50)
        print("Running scalability experiment...")
        experiment_city_count()
    else:
        print("Invalid choice. Running main demo...")
        main_demo()

if __name__ == "__main__":
    main()