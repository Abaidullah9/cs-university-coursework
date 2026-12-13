import os
import time
import statistics
from typing import Dict, List, Any
from datetime import datetime
import threading

from .database_connectors import DatabaseConnectors
from .operations import DatabaseOperations
from .reporting import ReportGenerator

class DatabaseBenchmarker:
    def __init__(self):
        self.connectors = DatabaseConnectors()
        self.operations = DatabaseOperations(self.connectors)
        self.reporter = ReportGenerator()
        self.results: Dict[str, List[Dict[str, Any]]] = {}
        self.crud_results: Dict[str, List[Dict[str, Any]]] = {}
        
    def initialize_databases(self, dataset_size: int = 1000):
        """Initialize all databases with sample data"""
        self.connectors.initialize_databases(dataset_size)
        
    def benchmark_crud_operations(self, iterations: int = 5):
        """Benchmark all CRUD operations with timing"""
        self.operations.validate_schema()
        self.benchmark_query("INSERT Operation", self.operations.insert_operation, iterations)
        self.benchmark_query("SELECT Operation", self.operations.select_operation, iterations)
        self.benchmark_query("UPDATE Operation", self.operations.update_operation, iterations)
        self.benchmark_query("DELETE Operation", self.operations.delete_operation, iterations)
        self.benchmark_query_with_index_toggle("Indexed SELECT", self.operations.select_operation, iterations)
        self.benchmark_query_with_index_toggle("Indexed JOIN", self.operations.join_operation, iterations)
        self.benchmark_parallel_operations(iterations)
        
    def benchmark_query(self, query_name: str, query_func: callable, iterations: int = 5, parallel: bool = False):
        """Benchmark a query across all databases"""
        results = {db: [] for db in self.connectors.connections.keys()}
        
        for i in range(iterations):
            if parallel:
                results = self._run_parallel_benchmark(query_func, results)
            else:
                results = self._run_sequential_benchmark(query_func, results)
        
        stats = self._calculate_stats(results)
        self._store_results(query_name, stats)
        return stats
        
    def _run_parallel_benchmark(self, query_func, results):
        """Run benchmark in parallel threads"""
        thread_results = {}
        threads = []
        
        def thread_target(db_type):
            thread_results[db_type] = self._execute_query(query_func, db_type)
            
        for db_type in results.keys():
            t = threading.Thread(target=thread_target, args=(db_type,))
            threads.append(t)
            t.start()
            
        for t in threads:
            t.join()
            
        for db_type, elapsed in thread_results.items():
            if elapsed is not None:
                results[db_type].append(elapsed)
        return results
        
    def _run_sequential_benchmark(self, query_func, results):
        """Run benchmark sequentially"""
        for db_type in results.keys():
            elapsed = self._execute_query(query_func, db_type)
            if elapsed is not None:
                results[db_type].append(elapsed)
        return results
        
    def _execute_query(self, query_func, db_type):
        """Execute a single query and return timing"""
        try:
            if db_type == 'postgresql':
                self.connectors.connections['postgresql'].rollback()
                
            start = time.perf_counter()
            query_func(db_type)
            
            if db_type in ['sqlserver', 'postgresql']:
                self.connectors.connections[db_type].commit()
                
            return time.perf_counter() - start
        except Exception as e:
            print(f"Error benchmarking {db_type}: {e}")
            if db_type in ['sqlserver', 'postgresql']:
                self.connectors.connections[db_type].rollback()
            return None
    
    def _calculate_stats(self, results):
        """Calculate statistics from benchmark results"""
        return {
            db: {
                'min': min(times),
                'max': max(times),
                'avg': statistics.mean(times),
                'median': statistics.median(times),
                'stdev': statistics.stdev(times) if len(times) > 1 else 0
            }
            for db, times in results.items() if times
        }
        
    def _store_results(self, query_name, stats):
        """Store benchmark results"""
        if query_name not in self.results:
            self.results[query_name] = []
        self.results[query_name].append(stats)
        
        if any(op in query_name.lower() for op in ['insert', 'select', 'update', 'delete']):
            if query_name not in self.crud_results:
                self.crud_results[query_name] = []
            self.crud_results[query_name].append(stats)
    
    def benchmark_query_with_index_toggle(self, query_name: str, query_func: callable, iterations: int):
        """Benchmark with and without indexes"""
        self.operations.toggle_indexes(True)
        self.benchmark_query(f"{query_name} (With Indexes)", query_func, iterations)
        
        self.operations.toggle_indexes(False)
        self.benchmark_query(f"{query_name} (Without Indexes)", query_func, iterations)
        
        self.operations.toggle_indexes(True)
        
    def benchmark_parallel_operations(self, iterations: int = 5):
        """Benchmark parallel execution of operations"""
        operations = [
            ("Parallel SELECT", self.operations.select_operation),
            ("Parallel INSERT", self.operations.insert_operation),
            ("Parallel UPDATE", self.operations.update_operation),
            ("Parallel JOIN", self.operations.join_operation)
        ]
        
        for name, operation in operations:
            self.benchmark_query(name, operation, iterations, parallel=True)
    
    def generate_report(self):
        """Generate all reports"""
        if not self.results:
            print("No benchmark results to report. Run benchmarks first.")
            return
            
        self.reporter.save_benchmark_data(self.results, self.crud_results)
        self.reporter.generate_visual_reports(self.results, self.crud_results)
        self.reporter.generate_text_report(self.results, self.crud_results)