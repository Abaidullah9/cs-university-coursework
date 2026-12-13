import os
import statistics
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt
from typing import Dict, List, Any

class ReportGenerator:
    def __init__(self):
        self.report_dir = "benchmark_reports"
        os.makedirs(self.report_dir, exist_ok=True)
    
    def save_benchmark_data(self):
        """Save benchmark data to CSV files with operation timestamps"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            csv_dir = os.path.join(self.report_dir, "csv_data")
            os.makedirs(csv_dir, exist_ok=True)
            
            # Save main benchmark results
            for query_name, stats_list in self.results.items():
                data = []
                for iteration, stats in enumerate(stats_list, 1):
                    for db, metrics in stats.items():
                        data.append({
                            'Query': query_name,
                            'Database': db,
                            'Iteration': iteration,
                            'Min_Time_sec': metrics['min'],
                            'Max_Time_sec': metrics['max'],
                            'Avg_Time_sec': metrics['avg'],
                            'Median_Time_sec': metrics['median'],
                            'Std_Dev_sec': metrics['stdev'],
                            'Timestamp': datetime.now().isoformat()
                        })
                
                df = pd.DataFrame(data)
                filename = f"{query_name.lower().replace(' ', '_')}_{timestamp}.csv"
                filepath = os.path.join(csv_dir, filename)
                df.to_csv(filepath, index=False, float_format='%.6f')
                print(f"Saved benchmark data to {filepath}")
            
            # Save CRUD-specific results with more detail
            if self.crud_results:
                crud_filepath = os.path.join(csv_dir, f"crud_operations_{timestamp}.csv")
                crud_data = []
                
                for query_name, stats_list in self.crud_results.items():
                    for iteration, stats in enumerate(stats_list, 1):
                        for db, metrics in stats.items():
                            crud_data.append({
                                'Operation': query_name,
                                'Database': db,
                                'Iteration': iteration,
                                'Execution_Time': metrics['avg'],
                                'Timestamp': datetime.now().isoformat(),
                                'Operation_Type': query_name.split()[0].upper()
                            })
                
                crud_df = pd.DataFrame(crud_data)
                crud_df.to_csv(crud_filepath, index=False, float_format='%.6f')
                print(f"Saved CRUD operation data to {crud_filepath}")
        except Exception as e:
            print(f"Error saving benchmark data: {e}")
            raise

    def generate_visual_reports(self):
        """Generate visual reports including CRUD operation timelines"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            graph_dir = os.path.join(self.report_dir, "graphs")
            os.makedirs(graph_dir, exist_ok=True)
            
            # 1. Overall performance comparison chart
            self._generate_performance_chart(graph_dir, timestamp)
            
            # 2. Individual query charts
            for query_name in self.results.keys():
                self._generate_query_bar_chart(query_name, graph_dir, timestamp)
            
            # 3. CRUD operation timeline chart
            if self.crud_results:
                self._generate_crud_timeline_chart(graph_dir, timestamp)
            
            # 4. Indexing impact comparison charts
            self._generate_index_comparison_charts(graph_dir, timestamp)
        except Exception as e:
            print(f"Error generating visual reports: {e}")
            raise

    def _generate_performance_chart(self, output_dir, timestamp):
        """Generate overall performance comparison chart"""
        try:
            # Prepare data
            data = []
            for query_name, stats_list in self.results.items():
                for iteration, stats in enumerate(stats_list, 1):
                    for db, metrics in stats.items():
                        data.append({
                            'Query': query_name,
                            'Database': db,
                            'Time': metrics['avg'],
                            'Iteration': iteration
                        })
            
            df = pd.DataFrame(data)
            
            # Group by database and calculate average time
            avg_times = df.groupby('Database')['Time'].mean().sort_values()
            
            # Plot
            plt.figure(figsize=(12, 6))
            avg_times.plot(kind='bar', color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
            plt.title('Overall Database Performance Comparison', pad=15)
            plt.ylabel('Average Execution Time (seconds)', labelpad=10)
            plt.xlabel('Database', labelpad=10)
            plt.xticks(rotation=45)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.tight_layout()
            
            # Save
            filename = f"overall_performance_{timestamp}.png"
            filepath = os.path.join(output_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            plt.close()
            print(f"Generated overall performance chart at {filepath}")
        except Exception as e:
            print(f"Error generating performance chart: {e}")
            raise

    def _generate_query_bar_chart(self, query_name, output_dir, timestamp):
        """Generate bar chart for a specific query"""
        try:
            # Get the stats for this query
            stats = self.results[query_name][0]  # First iteration
            
            # Prepare data
            databases = []
            times = []
            for db, metrics in stats.items():
                databases.append(db)
                times.append(metrics['avg'])
            
            # Plot
            plt.figure(figsize=(10, 6))
            bars = plt.bar(databases, times, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
            
            # Add value labels
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width()/2., height,
                         f'{height:.4f}',
                         ha='center', va='bottom')
            
            plt.title(f'Performance: {query_name}', pad=15)
            plt.ylabel('Execution Time (seconds)', labelpad=10)
            plt.xlabel('Database', labelpad=10)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.tight_layout()
            
            # Save
            filename = f"{query_name.lower().replace(' ', '_')}_{timestamp}.png"
            filepath = os.path.join(output_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            plt.close()
            print(f"Generated query chart at {filepath}")
        except Exception as e:
            print(f"Error generating query chart for {query_name}: {e}")
            raise

    def _generate_crud_timeline_chart(self, output_dir, timestamp):
        """Generate timeline chart for CRUD operations"""
        try:
            plt.figure(figsize=(14, 8))
            
            # Prepare data
            data = []
            for query_name, stats_list in self.crud_results.items():
                for iteration, stats in enumerate(stats_list, 1):
                    for db, metrics in stats.items():
                        data.append({
                            'Operation': query_name,
                            'Database': db,
                            'Iteration': iteration,
                            'Time': metrics['avg'],
                            'Timestamp': datetime.now()
                        })
            
            df = pd.DataFrame(data)
            
            # Pivot for plotting
            pivot_df = df.pivot_table(index='Operation', columns='Database', values='Time', aggfunc='mean')
            
            # Plot
            ax = pivot_df.plot(kind='bar', rot=45, figsize=(14, 8), width=0.8, colormap='viridis')
            plt.title('CRUD Operation Performance Timeline', pad=20)
            plt.ylabel('Execution Time (seconds)', labelpad=10)
            plt.xlabel('Operation Type', labelpad=10)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.legend(title='Database')
            plt.tight_layout()
            
            # Save
            filename = f"crud_timeline_{timestamp}.png"
            filepath = os.path.join(output_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            plt.close()
            print(f"Generated CRUD timeline chart at {filepath}")
        except Exception as e:
            print(f"Error generating CRUD timeline chart: {e}")
            raise

    def _generate_index_comparison_charts(self, output_dir, timestamp):
        """Generate charts comparing performance with and without indexes"""
        try:
            indexed_data = {}
            non_indexed_data = {}
            
            # Separate indexed vs non-indexed results
            for query_name, stats_list in self.results.items():
                if "(With Indexes)" in query_name:
                    base_name = query_name.replace(" (With Indexes)", "")
                    indexed_data[base_name] = stats_list
                elif "(Without Indexes)" in query_name:
                    base_name = query_name.replace(" (Without Indexes)", "")
                    non_indexed_data[base_name] = stats_list
            
            # Generate comparison charts for each query type
            for query_name in indexed_data.keys():
                if query_name in non_indexed_data:
                    plt.figure(figsize=(12, 6))
                    
                    # Prepare data
                    indexed_stats = indexed_data[query_name][0]  # First iteration
                    non_indexed_stats = non_indexed_data[query_name][0]
                    
                    # Create DataFrame for plotting
                    df = pd.DataFrame({
                        'Database': list(indexed_stats.keys()),
                        'With Indexes': [v['avg'] for v in indexed_stats.values()],
                        'Without Indexes': [v['avg'] for v in non_indexed_stats.values()]
                    })
                    
                    # Plot
                    ax = df.plot(x='Database', kind='bar', rot=0, width=0.8)
                    plt.title(f'Indexing Impact: {query_name}', pad=15)
                    plt.ylabel('Execution Time (seconds)', labelpad=10)
                    plt.xlabel('Database', labelpad=10)
                    plt.grid(axis='y', linestyle='--', alpha=0.7)
                    plt.legend(title='Index Status')
                    plt.tight_layout()
                    
                    # Save
                    filename = f"index_impact_{query_name.lower().replace(' ', '_')}_{timestamp}.png"
                    filepath = os.path.join(output_dir, filename)
                    plt.savefig(filepath, dpi=300, bbox_inches='tight')
                    plt.close()
                    print(f"Generated index impact chart at {filepath}")
        except Exception as e:
            print(f"Error generating index comparison charts: {e}")
            raise

    def generate_text_report(self):
        """Generate detailed text report including CRUD operation analysis and recommendations"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_path = os.path.join(self.report_dir, f"benchmark_report_{timestamp}.txt")

            with open(report_path, 'w') as f:
                # Write report header
                self._write_header(f)

                # Write overall performance summary
                self._write_overall_performance(f)

                # Write CRUD operation analysis
                if self.crud_results:
                    self._write_crud_analysis(f)

                # Write indexing impact analysis
                self._write_indexing_analysis(f)

                # Write recommendations section
                self._write_recommendations(f)

            print(f"Generated comprehensive text report at {report_path}")
        except Exception as e:
            print(f"Error generating text report: {e}")
            raise

    def _write_header(self, f):
        """Write the header section of the report"""
        f.write("="*80 + "\n")
        f.write("DATABASE BENCHMARK REPORT\n".center(80) + "\n")
        f.write(f"Generated: {datetime.now()}\n")
        f.write("="*80 + "\n\n")

    def _write_overall_performance(self, f):
        """Write the overall database performance summary"""
        f.write("PERFORMANCE SUMMARY\n")
        f.write("-"*80 + "\n")

        db_stats = {}
        for db in ['sqlserver', 'postgresql', 'mongodb', 'redis']:
            times = [
                stat[db]['avg']
                for query_stats in self.results.values()
                for stat in query_stats
                if db in stat
            ]
            if times:
                db_stats[db] = {
                    'avg': statistics.mean(times),
                    'min': min(times),
                    'max': max(times)
                }

        f.write("\nOVERALL PERFORMANCE (AVERAGE ACROSS ALL QUERIES):\n\n")
        f.write(f"{'Database':<15} {'Avg Time (s)':<15} {'Min Time (s)':<15} {'Max Time (s)':<15}\n")
        f.write("-"*60 + "\n")
        for db, stats in sorted(db_stats.items(), key=lambda x: x[1]['avg']):
            f.write(f"{db:<15} {stats['avg']:<15.6f} {stats['min']:<15.6f} {stats['max']:<15.6f}\n")
        f.write("\n")

    def _write_crud_analysis(self, f):
        """Write the CRUD operation performance analysis"""
        f.write("CRUD OPERATION ANALYSIS\n")
        f.write("-"*80 + "\n\n")

        crud_stats = {}
        for op_name, stats_list in self.crud_results.items():
            for stats in stats_list:
                for db, metrics in stats.items():
                    crud_stats.setdefault(op_name, {}).setdefault(db, []).append(metrics['avg'])

        f.write(f"{'Operation':<20} {'Database':<15} {'Avg Time (s)':<15} {'Min Time (s)':<15} {'Max Time (s)':<15}\n")
        f.write("-"*80 + "\n")
        for op_name, db_data in crud_stats.items():
            for db, times in db_data.items():
                f.write(f"{op_name:<20} {db:<15} {statistics.mean(times):<15.6f} {min(times):<15.6f} {max(times):<15.6f}\n")
        f.write("\n")

    def _write_indexing_analysis(self, f):
        """Write the indexing impact analysis"""
        f.write("INDEXING IMPACT ANALYSIS\n")
        f.write("-"*80 + "\n")

        indexed_queries = [q for q in self.results.keys() if "(With Indexes)" in q]
        for query in indexed_queries:
            base_name = query.replace(" (With Indexes)", "")
            non_indexed_name = f"{base_name} (Without Indexes)"

            if non_indexed_name in self.results:
                indexed_stats = self.results[query][0]
                non_indexed_stats = self.results[non_indexed_name][0]

                f.write(f"\n{base_name}:\n")
                f.write(f"{'Database':<15} {'With Indexes':<15} {'Without Indexes':<15} {'Improvement':<15}\n")
                f.write("-"*60 + "\n")
                for db in indexed_stats.keys():
                    indexed_time = indexed_stats[db]['avg']
                    non_indexed_time = non_indexed_stats[db]['avg']
                    improvement = ((non_indexed_time - indexed_time) / non_indexed_time) * 100
                    f.write(f"{db:<15} {indexed_time:<15.6f} {non_indexed_time:<15.6f} {improvement:<15.2f}%\n")
        f.write("\n")

    def _write_recommendations(self, f):
        """Write final recommendations based on performance analysis"""
        f.write("RECOMMENDATIONS\n")
        f.write("-"*80 + "\n")

        db_stats = {}
        for db in ['sqlserver', 'postgresql', 'mongodb', 'redis']:
            times = [
                stat[db]['avg']
                for query_stats in self.results.values()
                for stat in query_stats
                if db in stat
            ]
            if times:
                db_stats[db] = statistics.mean(times)

        if db_stats:
            fastest_db = min(db_stats.items(), key=lambda x: x[1])
            f.write(f"\n* Overall fastest database: {fastest_db[0]} (average {fastest_db[1]:.6f} seconds)\n")

        if self.crud_results:
            f.write("\n* Best database per CRUD operation:\n")
            for op_name, stats_list in self.crud_results.items():
                best_db = None
                best_time = float('inf')
                for stats in stats_list:
                    for db, metrics in stats.items():
                        if metrics['avg'] < best_time:
                            best_time = metrics['avg']
                            best_db = db
                if best_db:
                    f.write(f"  - {op_name}: {best_db} ({best_time:.6f} sec)\n")

        f.write("\n* Indexing recommendations:\n")
        indexed_queries = [q for q in self.results.keys() if "(With Indexes)" in q]
        for query in indexed_queries:
            base_name = query.replace(" (With Indexes)", "")
            non_indexed_name = f"{base_name} (Without Indexes)"

            if non_indexed_name in self.results:
                indexed_stats = self.results[query][0]
                non_indexed_stats = self.results[non_indexed_name][0]

                improvements = [
                    ((non_indexed_stats[db]['avg'] - indexed_stats[db]['avg']) / non_indexed_stats[db]['avg']) * 100
                    for db in indexed_stats.keys()
                ]
                avg_improvement = statistics.mean(improvements)
                f.write(f"  - {base_name}: Average improvement with indexes: {avg_improvement:.2f}%\n")
        f.write("\n")

        """Write recommendations"""
        # ... (same implementation as original)