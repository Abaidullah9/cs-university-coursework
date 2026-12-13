import os
import argparse
from .benchmarker import DatabaseBenchmarker
from .menu import run_benchmark_tool


def main():
    """Main entry point for the Database Benchmark Tool."""
    # Check if command line arguments are provided
    if len(os.sys.argv) > 1:
        run_cli_mode()
    else:
        run_interactive_mode()

def run_cli_mode():
    """Run the benchmark tool in command line interface mode."""
    parser = argparse.ArgumentParser(
        description="Database Benchmark Tool - Command Line Interface",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter
    )
    
    # Database initialization arguments
    parser.add_argument('--init', action='store_true',
                       help="Initialize databases with sample data")
    parser.add_argument('--dataset-size', type=int, default=1000,
                       help="Number of records to create during initialization")
    
    # Benchmark test arguments
    parser.add_argument('--all', action='store_true',
                       help="Run all benchmark tests")
    parser.add_argument('--select', action='store_true',
                       help="Run SELECT operation benchmark")
    parser.add_argument('--join', action='store_true',
                       help="Run JOIN operation benchmark")
    parser.add_argument('--aggregate', action='store_true',
                       help="Run AGGREGATION operation benchmark")
    parser.add_argument('--index', action='store_true',
                       help="Run indexing impact benchmark")
    parser.add_argument('--crud', action='store_true',
                       help="Run CRUD operations benchmark")
    
    # Configuration arguments
    parser.add_argument('--iterations', type=int, default=5,
                       help="Number of iterations for each benchmark")
    parser.add_argument('--report', action='store_true',
                       help="Generate performance reports after benchmarking")
    
    args = parser.parse_args()
    benchmarker = DatabaseBenchmarker()
    
    try:
        # Initialize databases if requested
        if args.init:
            print(f"Initializing databases with {args.dataset_size} records...")
            benchmarker.initialize_databases(args.dataset_size)
            print("Database initialization completed successfully.\n")
        
        # Run benchmarks based on arguments
        ran_benchmarks = False
        
        if args.all or args.select:
            print("Running SELECT operation benchmark...")
            benchmarker.benchmark_query("Simple SELECT", benchmarker.operations.select_operation, args.iterations)
            ran_benchmarks = True
        
        if args.all or args.join:
            print("Running JOIN operation benchmark...")
            benchmarker.benchmark_query("JOIN Query", benchmarker.operations.join_operation, args.iterations)
            ran_benchmarks = True
        
        if args.all or args.aggregate:
            print("Running AGGREGATION operation benchmark...")
            benchmarker.benchmark_query("Aggregation Query", benchmarker.operations.aggregation_operation, args.iterations)
            ran_benchmarks = True
        
        if args.all or args.index:
            print("Running INDEXING impact benchmark...")
            benchmarker.benchmark_query_with_index_toggle("Indexing Impact", benchmarker.operations.select_operation, args.iterations)
            ran_benchmarks = True
        
        if args.all or args.crud:
            print("Running CRUD operations benchmark...")
            benchmarker.benchmark_crud_operations(args.iterations)
            ran_benchmarks = True
        
        # Generate reports if requested or if benchmarks were run
        if args.report or (ran_benchmarks and not args.all):
            print("\nGenerating performance reports...")
            benchmarker.generate_report()
        
        if not any([args.init, args.all, args.select, args.join, args.aggregate, args.index, args.crud, args.report]):
            print("\nNo operations specified. Use --help for usage information.")
    
    except Exception as e:
        print(f"\nError during benchmark execution: {e}")
        raise

def run_interactive_mode():
    """Run the benchmark tool in interactive menu mode."""
    print("\nStarting Database Benchmark Tool in interactive mode...")
    benchmarker = DatabaseBenchmarker()
    run_benchmark_tool(benchmarker)

if __name__ == "__main__":
    main()