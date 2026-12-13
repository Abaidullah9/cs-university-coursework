from .benchmarker import DatabaseBenchmarker
def display_menu():
    """Display the main menu"""
    # ... (same implementation as original)
    """Display the main menu with a clean interface"""
    print("\n" + "="*60)
    print(" DATABASE BENCHMARK TOOL ".center(60, '='))
    print("="*60)
    print("\nMAIN MENU:")
    print("1. Initialize databases (required first step)")
    print("2. Run all benchmark tests")
    print("3. Run specific benchmark test")
    print("4. Generate performance reports")
    print("5. Exit")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-5): ").strip()
            if choice in ['1', '2', '3', '4', '5']:
                return int(choice)
            print("Invalid input. Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def display_benchmark_menu():
    """Display the benchmark selection menu"""
    # ... (same implementation as original)
    """Display the benchmark selection menu"""
    print("\n" + "="*60)
    print(" BENCHMARK SELECTION ".center(60, '='))
    print("="*60)
    print("\nSelect benchmark to run:")
    print("1. Simple SELECT")
    print("2. JOIN Query")
    print("3. Aggregation Query")
    print("4. Indexing Impact")
    print("5. CRUD Operations")
    print("6. Back to main menu")
    
    while True:
        try:
            choice = input("\nEnter your choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return int(choice)
            print("Invalid input. Please enter a number between 1 and 6.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def run_benchmark_tool(benchmarker):
    """Run the benchmark tool with menu interface"""
    # ... (same implementation as original, but takes benchmarker as parameter)
    """Main function to run the benchmark tool with improved menu interface"""
    benchmarker = DatabaseBenchmarker()
    
    while True:
        choice = display_menu()
        
        if choice == 1:  # Initialize databases
            try:
                print("\n" + "="*60)
                print(" DATABASE INITIALIZATION ".center(60, '='))
                print("="*60)
                
                size = input("\nEnter number of records to create (default 1000): ").strip()
                size = int(size) if size.isdigit() else 1000
                
                print("\nInitializing databases...")
                benchmarker.initialize_databases(size)
                print("\nDatabase initialization completed successfully.")
            except Exception as e:
                print(f"\nError during initialization: {e}")
        
        elif choice == 2:  # Run all benchmarks
            try:
                print("\n" + "="*60)
                print(" RUNNING ALL BENCHMARKS ".center(60, '='))
                print("="*60)
                
                iterations = input("\nEnter number of iterations (default 5): ").strip()
                iterations = int(iterations) if iterations.isdigit() else 5
                
                print("\nRunning all benchmark tests...")
                benchmarker.benchmark_query("Simple SELECT", benchmarker.select_operation, iterations)
                benchmarker.benchmark_query("JOIN Query", benchmarker.join_operation, iterations)
                benchmarker.benchmark_query("Aggregation Query", benchmarker.aggregation_operation, iterations)
                benchmarker.benchmark_query_with_index_toggle("Indexing Impact", benchmarker.select_operation, iterations)
                benchmarker.benchmark_crud_operations(iterations)
                
                print("\nAll benchmark tests completed.")
            except Exception as e:
                print(f"\nError during benchmarking: {e}")
        
        elif choice == 3:  # Run specific benchmark
            while True:
                test_choice = display_benchmark_menu()
                
                if test_choice == 6:  # Back to main menu
                    break
                
                try:
                    iterations = input("\nEnter number of iterations (default 5): ").strip()
                    iterations = int(iterations) if iterations.isdigit() else 5
                    
                    if test_choice == 1:
                        benchmarker.benchmark_query("Simple SELECT", benchmarker.select_operation, iterations)
                    elif test_choice == 2:
                        benchmarker.benchmark_query("JOIN Query", benchmarker.join_operation, iterations)
                    elif test_choice == 3:
                        benchmarker.benchmark_query("Aggregation Query", benchmarker.aggregation_operation, iterations)
                    elif test_choice == 4:
                        benchmarker.benchmark_query_with_index_toggle("Indexing Impact", benchmarker.select_operation, iterations)
                    elif test_choice == 5:
                        benchmarker.benchmark_crud_operations(iterations)
                    
                    print("\nBenchmark test completed.")
                except Exception as e:
                    print(f"\nError during benchmarking: {e}")
        
        elif choice == 4:  # Generate reports
            if not benchmarker.results:
                print("\nNo benchmark results available. Please run tests first.")
                continue
            
            print("\n" + "="*60)
            print(" GENERATING REPORTS ".center(60, '='))
            print("="*60)
            
            try:
                benchmarker.generate_report()
            except Exception as e:
                print(f"\nError during report generation: {e}")
        
        elif choice == 5:  # Exit
            print("\n" + "="*60)
            print(" THANK YOU FOR USING THE BENCHMARK TOOL ".center(60, '='))
            print("="*60)
            print("\nExiting the benchmark tool. Goodbye!\n")
            break