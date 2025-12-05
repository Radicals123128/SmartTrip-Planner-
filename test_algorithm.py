import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import find_optimal_packages

def test_algorithm():
    # Test case 1: Basic functionality
    result = find_optimal_packages(1000, 5, [])
    print("Test 1 - Basic functionality:")
    print(f"Found {len(result)} packages")
    for item in result:
        print(f"  - {item['destination']['name']}: ${item['total_cost']}, Score: {item['value_score']:.2f}")
    print()
    
    # Test case 2: Budget constraint
    result = find_optimal_packages(600, 5, [])
    print("Test 2 - Budget constraint (₹600 for 5 days):")
    print(f"Found {len(result)} packages")
    for item in result:
        print(f"  - {item['destination']['name']}: ${item['total_cost']}, Score: {item['value_score']:.2f}")
    print()
    
    # Test case 3: Preference filtering
    result = find_optimal_packages(1500, 7, ["Hiking", "Camping"])
    print("Test 3 - Preference filtering (Hiking, Camping):")
    print(f"Found {len(result)} packages")
    for item in result:
        print(f"  - {item['destination']['name']}: ${item['total_cost']}, Score: {item['value_score']:.2f}")
        print(f"    Activities: {item['destination']['activities']}")
    print()

if __name__ == "__main__":
    test_algorithm()