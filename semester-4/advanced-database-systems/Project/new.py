import os
import time
import argparse
import statistics
import matplotlib.pyplot as plt
import pandas as pd
from typing import Dict, List, Any
import pypyodbc  
import psycopg2
import pymongo
import redis
from pymongo import MongoClient
from datetime import datetime
from multiprocessing import Pool
import threading

class DatabaseBenchmarker:
    
    def __init__(self):
        self.connections: Dict[str, Any] = {}
        self.results: Dict[str, List[Dict[str, Any]]] = {}  
        self.crud_results: Dict[str, List[Dict[str, Any]]] = {}  
        self.report_dir = "benchmark_reports"
        os.makedirs(self.report_dir, exist_ok=True)
        self.setup_connections()
            
    def setup_connections(self):
        """Initialize connections to all databases"""
        try:
            # SQL Server connection
            self.connections['sqlserver'] = pypyodbc.connect(
                "DRIVER={SQL Server};"
                "SERVER=localhost\\SQL_INSTANCE;"
                "DATABASE=benchmark_db;"
                "Trusted_Connection=yes;"
            )
            
            # PostgreSQL connection
            self.connections['postgresql'] = psycopg2.connect(
                host='localhost',
                user='postgres',
                password='password',
                dbname='benchmark_db'
            )
            
            # MongoDB connection
            self.connections['mongodb'] = MongoClient('localhost', 27017)
            
            # Redis connection
            self.connections['redis'] = redis.Redis(host='localhost', port=6379, db=0)
            
            print("All database connections established successfully.")
        except Exception as e:
            print(f"Error establishing database connections: {e}")
            raise

    def initialize_databases(self, dataset_size: int = 1000):
        """Initialize all databases with sample data"""
        print(f"\nInitializing databases with {dataset_size} records...")
        
        try:
            self._initialize_sqlserver(dataset_size)
            self._initialize_postgresql(dataset_size)
            self._initialize_mongodb(dataset_size)
            self._initialize_redis(dataset_size)
            print("Database initialization complete.\n")
        except Exception as e:
            print(f"Error during database initialization: {e}")
            raise

    def _initialize_sqlserver(self, dataset_size: int):
        """Initialize SQL Server database with sample data"""
        try:
           with self.connections['sqlserver'].cursor() as cursor:
            # Create tables with all needed columns
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='users' AND xtype='U')
                    CREATE TABLE users (
                        id INT IDENTITY(1,1) PRIMARY KEY,
                        name NVARCHAR(100),
                        email NVARCHAR(100),
                        age INT,
                        created_at DATETIME DEFAULT GETDATE(),
                        updated_at DATETIME NULL
                    )
                """)
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='orders' AND xtype='U')
                    CREATE TABLE orders (
                        id INT IDENTITY(1,1) PRIMARY KEY,
                        user_id INT,
                        amount DECIMAL(10, 2),
                        product NVARCHAR(100),
                        FOREIGN KEY (user_id) REFERENCES users(id)
                    )
                """)
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sys.indexes WHERE name='idx_orders_user_id' AND object_id = OBJECT_ID('orders'))
                    CREATE INDEX idx_orders_user_id ON orders(user_id)
                """)
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sys.indexes WHERE name='idx_orders_product' AND object_id = OBJECT_ID('orders'))
                    CREATE INDEX idx_orders_product ON orders(product)
                """)
                # Create indexes
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sys.indexes WHERE name='idx_name' AND object_id = OBJECT_ID('users'))
                    CREATE INDEX idx_name ON users(name)
                """)
                
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sys.indexes WHERE name='idx_email' AND object_id = OBJECT_ID('users'))
                    CREATE INDEX idx_email ON users(email)
                """)
                
                cursor.execute("""
                    IF NOT EXISTS (SELECT * FROM sys.indexes WHERE name='idx_age' AND object_id = OBJECT_ID('users'))
                    CREATE INDEX idx_age ON users(age)
                """)
                
                # Reduced batch size to comply with SQL Server limits
                batch_size = 100  # Reduced from 1000 to 100 to avoid hitting the row value limit
                for i in range(1, dataset_size + 1, batch_size):
                    batch_end = min(i + batch_size, dataset_size + 1)
                    
                    # Insert users one by one to get their IDs
                    for user_id in range(i, batch_end):
                        cursor.execute("""
                            INSERT INTO users (name, email, age)
                            VALUES (?, ?, ?)
                        """, (f"User {user_id}", f"user{user_id}@example.com", user_id % 80 + 18))
                        
                        # Insert orders for this user
                        for j in range(1, 6):  # 5 orders per user
                            cursor.execute("""
                                INSERT INTO orders (user_id, amount, product)
                                VALUES (?, ?, ?)
                            """, (user_id, (user_id * j) % 1000, f"Product {(user_id + j) % 10}"))
                    
                    self.connections['sqlserver'].commit()
        except Exception as e:
            self.connections['sqlserver'].rollback()
            raise
   
    def _initialize_postgresql(self, dataset_size: int):
        """Initialize PostgreSQL database with sample data"""
        try:
            with self.connections['postgresql'].cursor() as cursor:
                # Create tables with all needed columns
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS users (
                        id SERIAL PRIMARY KEY,
                        name VARCHAR(100),
                        email VARCHAR(100),
                        age INT,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP NULL
                    )
                """)
                
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS orders (
                        id SERIAL PRIMARY KEY,
                        user_id INT,
                        amount DECIMAL(10, 2),
                        product VARCHAR(100),
                        FOREIGN KEY (user_id) REFERENCES users(id)
                    )
                """)
                    
                # Create indexes
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_name ON users (name)")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_email ON users (email)")
                cursor.execute("CREATE INDEX IF NOT EXISTS idx_age ON users (age)")
                
                # Insert sample data in batches
                batch_size = 1000
                for i in range(1, dataset_size + 1, batch_size):
                    batch_end = min(i + batch_size, dataset_size + 1)
                    
                    # Insert users
                    users_values = []
                    for user_id in range(i, batch_end):
                        users_values.append(f"('User {user_id}', 'user{user_id}@example.com', {user_id % 80 + 18})")
                    
                    cursor.execute(f"""
                        INSERT INTO users (name, email, age)
                        VALUES {','.join(users_values)}
                    """)
                    
                    # Insert orders
                    orders_values = []
                    for user_id in range(i, batch_end):
                        for j in range(1, 6):  # 5 orders per user
                            orders_values.append(f"({user_id}, {(user_id * j) % 1000}, 'Product {(user_id + j) % 10}')")
                    
                    cursor.execute(f"""
                        INSERT INTO orders (user_id, amount, product)
                        VALUES {','.join(orders_values)}
                    """)
                
                self.connections['postgresql'].commit()
        except Exception as e:
            self.connections['postgresql'].rollback()
            raise

    def _initialize_mongodb(self, dataset_size: int):
        """Initialize MongoDB with sample data"""
        try:
            db = self.connections['mongodb'].benchmark_db
            
            # Drop existing collections
            db.users.drop()
            db.orders.drop()
            
            # Create collections and indexes
            users = db.users
            orders = db.orders
            
            users.create_index([("name", pymongo.ASCENDING)])
            users.create_index([("email", pymongo.ASCENDING)])
            users.create_index([("age", pymongo.ASCENDING)])
            
            # Insert sample data in batches
            batch_size = 1000
            for i in range(1, dataset_size + 1, batch_size):
                batch_end = min(i + batch_size, dataset_size + 1)
                
                # Prepare user documents
                user_docs = []
                for user_id in range(i, batch_end):
                    user_docs.append({
                        "name": f"User {user_id}",
                        "email": f"user{user_id}@example.com",
                        "age": user_id % 80 + 18,
                        "created_at": datetime.now()
                    })
                
                # Insert users and get their IDs
                result = users.insert_many(user_docs)
                user_ids = result.inserted_ids
                
                # Prepare order documents
                order_docs = []
                for idx, user_id in enumerate(user_ids):
                    actual_user_num = i + idx
                    for j in range(1, 6):  # 5 orders per user
                        order_docs.append({
                            "user_id": user_id,
                            "amount": (actual_user_num * j) % 1000,
                            "product": f"Product {(actual_user_num + j) % 10}"
                        })
                
                # Insert orders
                orders.insert_many(order_docs)
        except Exception as e:
            raise

    def _initialize_redis(self, dataset_size: int):
        """Initialize Redis with sample data"""
        try:
            r = self.connections['redis']
            
            # Flush existing data
            r.flushdb()
            
            # Insert sample data in batches
            batch_size = 1000
            for i in range(1, dataset_size + 1, batch_size):
                batch_end = min(i + batch_size, dataset_size + 1)
                
                pipe = r.pipeline()
                
                for user_id in range(i, batch_end):
                    user_key = f"user:{user_id}"
                    pipe.hset(user_key, mapping={
                        "name": f"User {user_id}",
                        "email": f"user{user_id}@example.com",
                        "age": str(user_id % 80 + 18)
                    })
                    
                    # Add to secondary indexes
                    pipe.zadd("users:name", {user_key: hash(f"User {user_id}")})
                    pipe.zadd("users:email", {user_key: hash(f"user{user_id}@example.com")})
                    pipe.zadd("users:age", {user_key: user_id % 80 + 18})
                    
                    # Add orders
                    for j in range(1, 6):  # 5 orders per user
                        order_key = f"order:{user_id}:{j}"
                        pipe.hset(order_key, mapping={
                            "user_id": str(user_id),
                            "amount": str((user_id * j) % 1000),
                            "product": f"Product {(user_id + j) % 10}"
                        })
                        
                        # Add to product index
                        pipe.sadd(f"products:{(user_id + j) % 10}", order_key)
                
                pipe.execute()
        except Exception as e:
            raise

    def benchmark_crud_operations(self, iterations: int = 5):
        """Benchmark all CRUD operations with timing"""
        print(f"\nBenchmarking CRUD operations with {iterations} iterations...")
        try:
            self.validate_schema()
            self.verify_indexes()
            # Benchmark each operation
            self.benchmark_query("INSERT Operation", self.insert_operation, iterations)
            self.benchmark_query("SELECT Operation", self.select_operation, iterations)
            self.benchmark_query("UPDATE Operation", self.update_operation, iterations)
            self.benchmark_query("DELETE Operation", self.delete_operation, iterations)
            
            # Benchmark with and without indexes
            self.benchmark_query_with_index_toggle("Indexed SELECT", self.select_operation, iterations)
            self.benchmark_query_with_index_toggle("Indexed JOIN", self.join_operation, iterations)
            
            # Benchmark parallel execution
            self.benchmark_parallel_operations(iterations)
            
            print("CRUD benchmarking completed.\n")
        except Exception as e:
            print(f"Error during CRUD benchmarking: {e}")
            raise

    def benchmark_query_with_index_toggle(self, query_name: str, query_func: callable, iterations: int):
        """Benchmark a query with and without indexes"""
        try:
            # First run with indexes
            
            self.toggle_indexes(True)
            self.benchmark_query(f"{query_name} (With Indexes)", query_func, iterations)
            
            # Then run without indexes
            self.toggle_indexes(False)
            self.benchmark_query(f"{query_name} (Without Indexes)", query_func, iterations)
            
            # Re-enable indexes
            self.toggle_indexes(True)
        except Exception as e:
            print(f"Error during index toggle benchmarking: {e}")
            # Ensure indexes are re-enabled even if test fails
            try:
                self.toggle_indexes(True)
            except:
                pass
    def verify_indexes(self):
        """Verify required indexes exist in SQL Server"""
        try:
            with self.connections['sqlserver'].cursor() as cursor:
                cursor.execute("""
                    SELECT name FROM sys.indexes 
                    WHERE object_id = OBJECT_ID('users')
                    AND name IN ('idx_name', 'idx_email', 'idx_age')
                """)
                existing_indexes = [row[0] for row in cursor.fetchall()]
                print("Existing indexes in users table:", existing_indexes)
        except Exception as e:
            print(f"Error verifying indexes: {e}")
    def toggle_indexes(self, enable: bool):
        """Enable or disable indexes in databases that support it"""
        try:
            # SQL Server
            with self.connections['sqlserver'].cursor() as cursor:
                # Only toggle indexes that we know exist
                for index in ['idx_name', 'idx_email', 'idx_age']:
                    try:
                        if enable:
                            cursor.execute(f"ALTER INDEX {index} ON users REBUILD")
                        else:
                            cursor.execute(f"ALTER INDEX {index} ON users DISABLE")
                    except Exception as e:
                        print(f"Warning: Could not toggle index {index}: {str(e)}")
                        self.connections['sqlserver'].rollback()
                self.connections['sqlserver'].commit()

            # PostgreSQL - requires different syntax
            with self.connections['postgresql'].cursor() as cursor:
                # First reset any aborted transaction
                self.connections['postgresql'].rollback()
                
                # For PostgreSQL, we need to use SET to enable/disable index scans
                if enable:
                    cursor.execute("SET enable_indexscan = on")
                    cursor.execute("SET enable_bitmapscan = on")
                else:
                    cursor.execute("SET enable_indexscan = off")
                    cursor.execute("SET enable_bitmapscan = off")
                self.connections['postgresql'].commit()
                
        except Exception as e:
            print(f"Error toggling indexes: {e}")
            # Reset PostgreSQL connection if needed
            if 'postgresql' in self.connections:
                self.connections['postgresql'].rollback()   
    def insert_operation(self, db_type: str):
        """Benchmark insert operation"""
        try:
            timestamp = datetime.now()
            if db_type == 'sqlserver':
                with self.connections['sqlserver'].cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO users (name, email, age, created_at)
                        VALUES (?, ?, ?, ?)
                    """, (f"New User {timestamp}", f"newuser{timestamp}@example.com", 30, timestamp))
                    self.connections['sqlserver'].commit()
            elif db_type == 'postgresql':
                with self.connections['postgresql'].cursor() as cursor:
                    cursor.execute("""
                        INSERT INTO users (name, email, age, created_at)
                        VALUES (%s, %s, %s, %s)
                    """, (f"New User {timestamp}", f"newuser{timestamp}@example.com", 30, timestamp))
                    self.connections['postgresql'].commit()
            elif db_type == 'mongodb':
                db = self.connections['mongodb'].benchmark_db
                db.users.insert_one({
                    "name": f"New User {timestamp}",
                    "email": f"newuser{timestamp}@example.com",
                    "age": 30,
                    "created_at": timestamp
                })
            elif db_type == 'redis':
                r = self.connections['redis']
                user_id = int(time.time())
                r.hset(f"user:{user_id}", mapping={
                    "name": f"New User {timestamp}",
                    "email": f"newuser{timestamp}@example.com",
                    "age": "30",
                    "created_at": str(timestamp)
                })
        except Exception as e:
            print(f"Error during insert operation on {db_type}: {e}")
            raise

    def select_operation(self, db_type: str):
        """Benchmark select operation"""
        try:
            if db_type == 'sqlserver':
                with self.connections['sqlserver'].cursor() as cursor:
                    cursor.execute("SELECT TOP 100 * FROM users WHERE age > 25")
                    cursor.fetchall()
            elif db_type == 'postgresql':
                with self.connections['postgresql'].cursor() as cursor:
                    cursor.execute("SELECT * FROM users WHERE age > 25 LIMIT 100")
                    cursor.fetchall()
            elif db_type == 'mongodb':
                db = self.connections['mongodb'].benchmark_db
                list(db.users.find({"age": {"$gt": 25}}).limit(100))
            elif db_type == 'redis':
                r = self.connections['redis']
                user_ids = r.zrangebyscore("users:age", 26, 100, start=0, num=100)
                for user_id in user_ids:
                    r.hgetall(user_id)
        except Exception as e:
            print(f"Error during select operation on {db_type}: {e}")
            raise

    def update_operation(self, db_type: str):
        """Benchmark update operation"""
        try:
            timestamp = datetime.now()
            if db_type == 'sqlserver':
                with self.connections['sqlserver'].cursor() as cursor:
                    cursor.execute("""
                        UPDATE TOP (1) users 
                        SET email = ?, updated_at = ?
                        FROM (SELECT TOP 1 id FROM users WHERE age > 25) AS t
                        WHERE users.id = t.id
                    """, (f"updated{timestamp}@example.com", timestamp))
                    self.connections['sqlserver'].commit()
            elif db_type == 'postgresql':
                with self.connections['postgresql'].cursor() as cursor:
                    cursor.execute("""
                        UPDATE users 
                        SET email = %s, updated_at = %s
                        WHERE id IN (
                            SELECT id FROM users WHERE age > 25 LIMIT 1
                        )
                    """, (f"updated{timestamp}@example.com", timestamp))
                    self.connections['postgresql'].commit()
            elif db_type == 'mongodb':
                db = self.connections['mongodb'].benchmark_db
                db.users.update_one(
                    {"age": {"$gt": 25}},
                    {"$set": {"email": f"updated{timestamp}@example.com", "updated_at": timestamp}}
                )
            elif db_type == 'redis':
                r = self.connections['redis']
                user_ids = r.zrangebyscore("users:age", 26, 100, start=0, num=1)
                if user_ids:
                    r.hset(user_ids[0], "email", f"updated{timestamp}@example.com")
                    r.hset(user_ids[0], "updated_at", str(timestamp))
        except Exception as e:
            print(f"Error during update operation on {db_type}: {e}")
            if db_type in ['sqlserver', 'postgresql']:
                self.connections[db_type].rollback()
            raise
    
    def delete_operation(self, db_type: str):
        """Benchmark delete operation"""
        try:
            if db_type == 'sqlserver':
                with self.connections['sqlserver'].cursor() as cursor:
                    # First insert a record to delete (to avoid deleting real data)
                    cursor.execute("""
                        INSERT INTO users (name, email, age)
                        VALUES (?, ?, ?)
                    """, ("User to delete", "delete@example.com", 99))
                    cursor.execute("DELETE TOP (1) FROM users WHERE email = 'delete@example.com'")
                    self.connections['sqlserver'].commit()
            elif db_type == 'postgresql':
                with self.connections['postgresql'].cursor() as cursor:
                    # First insert a record to delete
                    cursor.execute("""
                        INSERT INTO users (name, email, age)
                        VALUES (%s, %s, %s)
                    """, ("User to delete", "delete@example.com", 99))
                    # Use CTE for PostgreSQL DELETE with LIMIT equivalent
                    cursor.execute("""
                        WITH to_delete AS (
                            SELECT id FROM users WHERE email = 'delete@example.com' LIMIT 1
                        )
                        DELETE FROM users WHERE id IN (SELECT id FROM to_delete)
                    """)
                    self.connections['postgresql'].commit()
            elif db_type == 'mongodb':
                db = self.connections['mongodb'].benchmark_db
                db.users.insert_one({"name": "User to delete", "email": "delete@example.com", "age": 99})
                db.users.delete_one({"email": "delete@example.com"})
            elif db_type == 'redis':
                r = self.connections['redis']
                user_id = f"user:delete:{time.time()}"
                r.hset(user_id, mapping={
                    "name": "User to delete",
                    "email": "delete@example.com",
                    "age": "99",
                    "created_at": str(datetime.now()),
                    "updated_at": "None"
                })
                r.delete(user_id)
        except Exception as e:
            print(f"Error during delete operation on {db_type}: {e}")
            if db_type in ['sqlserver', 'postgresql']:
                self.connections[db_type].rollback()
            raise
  
    def join_operation(self, db_type: str):
        """Benchmark join operation"""
        try:
            if db_type == 'sqlserver':
                with self.connections['sqlserver'].cursor() as cursor:
                    cursor.execute("""
                        SELECT TOP 100 u.name, o.amount, o.product 
                        FROM users u JOIN orders o ON u.id = o.user_id 
                        WHERE u.age > 30
                    """)
                    cursor.fetchall()
            elif db_type == 'postgresql':
                with self.connections['postgresql'].cursor() as cursor:
                    cursor.execute("""
                        SELECT u.name, o.amount, o.product 
                        FROM users u JOIN orders o ON u.id = o.user_id 
                        WHERE u.age > 30
                        LIMIT 100
                    """)
                    cursor.fetchall()
            elif db_type == 'mongodb':
                db = self.connections['mongodb'].benchmark_db
                pipeline = [
                    {"$match": {"age": {"$gt": 30}}},
                    {"$lookup": {
                        "from": "orders",
                        "localField": "_id",
                        "foreignField": "user_id",
                        "as": "orders"
                    }},
                    {"$unwind": "$orders"},
                    {"$limit": 100}
                ]
                list(db.users.aggregate(pipeline))
            elif db_type == 'redis':
                r = self.connections['redis']
                user_ids = r.zrangebyscore("users:age", 31, 100, start=0, num=100)
                for user_id in user_ids:
                    user_data = r.hgetall(user_id)
                    order_keys = r.keys(f"order:{user_id.decode().split(':')[1]}:*")
                    for order_key in order_keys:
                        order_data = r.hgetall(order_key)
        except Exception as e:
            print(f"Error during join operation on {db_type}: {e}")
            raise

    def aggregation_operation(self, db_type: str):
        """Benchmark aggregation operation"""
        try:
            if db_type == 'sqlserver':
                with self.connections['sqlserver'].cursor() as cursor:
                    cursor.execute("""
                        SELECT product, COUNT(*) as count, AVG(amount) as avg_amount 
                        FROM orders 
                        GROUP BY product
                    """)
                    cursor.fetchall()
            elif db_type == 'postgresql':
                with self.connections['postgresql'].cursor() as cursor:
                    cursor.execute("""
                        SELECT product, COUNT(*) as count, AVG(amount) as avg_amount 
                        FROM orders 
                        GROUP BY product
                    """)
                    cursor.fetchall()
            elif db_type == 'mongodb':
                db = self.connections['mongodb'].benchmark_db
                pipeline = [
                    {"$group": {
                        "_id": "$product",
                        "count": {"$sum": 1},
                        "avg_amount": {"$avg": "$amount"}
                    }}
                ]
                list(db.orders.aggregate(pipeline))
            elif db_type == 'redis':
                r = self.connections['redis']
                products = [f"Product {i}" for i in range(10)]
                for product in products:
                    order_keys = r.smembers(f"products:{product[-1]}")
                    count = len(order_keys)
                    if count > 0:
                        total = 0
                        for order_key in order_keys:
                            amount = float(r.hget(order_key, "amount"))
                            total += amount
                        avg = total / count
        except Exception as e:
            print(f"Error during aggregation operation on {db_type}: {e}")
            raise

    def benchmark_parallel_operations(self, iterations: int = 5):
        """Benchmark parallel execution of operations"""
        print(f"\nBenchmarking parallel operations with {iterations} iterations...")
        
        try:
            # Define operations to run in parallel
            operations = [
                ("Parallel SELECT", self.select_operation),
                ("Parallel INSERT", self.insert_operation),
                ("Parallel UPDATE", self.update_operation),
                ("Parallel JOIN", self.join_operation)
            ]
            
            # Benchmark each operation in parallel
            for name, operation in operations:
                self.benchmark_query(name, operation, iterations, parallel=True)
            
            print("Parallel operations benchmarking completed.\n")
        except Exception as e:
            print(f"Error during parallel benchmarking: {e}")
            raise

    def benchmark_query(self, query_name: str, query_func: callable, iterations: int = 5, parallel: bool = False):
        """
        Benchmark a query across all databases
        If parallel=True, runs operations in parallel threads
        """
        results = {
            'sqlserver': [],
            'postgresql': [],
            'mongodb': [],
            'redis': []
        }
        
        print(f"\nBenchmarking: {query_name} {'(Parallel)' if parallel else ''}")
        
        def run_benchmark(db_type):
            try:
                # Reset transaction state for PostgreSQL if needed
                if db_type == 'postgresql':
                    self.connections['postgresql'].rollback()
                    
                start = time.perf_counter()
                query_func(db_type)
                
                # Commit successful operations
                if db_type in ['sqlserver', 'postgresql']:
                    self.connections[db_type].commit()
                    
                return time.perf_counter() - start
            except Exception as e:
                print(f"Error benchmarking {db_type}: {e}")
                # Rollback on error for SQL databases
                if db_type in ['sqlserver', 'postgresql']:
                    self.connections[db_type].rollback()
                return None
        
        # Run benchmark for specified iterations
        for i in range(iterations):
            print(f"Iteration {i + 1}/{iterations}")
            
            if parallel:
                # Run all databases in parallel threads
                threads = []
                thread_results = {}
                
                def thread_target(db_type):
                    thread_results[db_type] = run_benchmark(db_type)
                
                for db_type in results.keys():
                    t = threading.Thread(target=thread_target, args=(db_type,))
                    threads.append(t)
                    t.start()
                
                for t in threads:
                    t.join()
                
                for db_type, elapsed in thread_results.items():
                    if elapsed is not None:
                        results[db_type].append(elapsed)
            else:
                # Run sequentially
                for db_type in results.keys():
                    elapsed = run_benchmark(db_type)
                    if elapsed is not None:
                        results[db_type].append(elapsed)
        
        # Calculate statistics
        stats = {}
        for db, times in results.items():
            if times:  # Only calculate if we have results
                stats[db] = {
                    'min': min(times),
                    'max': max(times),
                    'avg': statistics.mean(times),
                    'median': statistics.median(times),
                    'stdev': statistics.stdev(times) if len(times) > 1 else 0
                }
        
        # Store results
        if query_name not in self.results:
            self.results[query_name] = []
        self.results[query_name].append(stats)
        
        # Also store in CRUD results if it's a CRUD operation
        if any(op in query_name.lower() for op in ['insert', 'select', 'update', 'delete']):
            if query_name not in self.crud_results:
                self.crud_results[query_name] = []
            self.crud_results[query_name].append(stats)
        
        return stats
    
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
            plt.figure(figsize=(16, 8))  # Increase figure width
            
            # Prepare data - clean operation names first
            data = []
            for query_name, stats_list in self.crud_results.items():
                clean_name = query_name.replace(" (With Indexes)", "").replace(" (Without Indexes)", "")
                clean_name = clean_name.replace("INDATE", "INSERT").replace("NIDATE", "DELETE")
                
                for iteration, stats in enumerate(stats_list, 1):
                    for db, metrics in stats.items():
                        data.append({
                            'Operation': clean_name,
                            'Database': db,
                            'Time': metrics['avg']
                        })
            
            df = pd.DataFrame(data)
            
            # Pivot and plot
            pivot_df = df.pivot_table(index='Operation', columns='Database', values='Time', aggfunc='mean')
            
            # Ensure consistent database naming
            pivot_df.columns = [col.lower().replace('monopdb', 'mongodb') for col in pivot_df.columns]
            
            ax = pivot_df.plot(kind='bar', rot=45, figsize=(16, 8), width=0.8)
            plt.title('CRUD Operation Performance Timeline', pad=20)
            plt.ylabel('Execution Time (seconds)', labelpad=10)
            plt.xlabel('Operation Type', labelpad=10)
            plt.grid(axis='y', linestyle='--', alpha=0.7)
            plt.legend(title='Database')
            
            # Adjust layout to prevent label cutoff
            plt.tight_layout()
            
            # Save
            filename = f"crud_timeline_{timestamp}.png"
            filepath = os.path.join(output_dir, filename)
            plt.savefig(filepath, dpi=300, bbox_inches='tight')
            plt.close()
            print(f"Generated CRUD timeline chart at {filepath}")
        except Exception as e:
            print(f"Error generating CRUD timeline chart: {e}")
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

            # Create a buffer to capture the report content
            from io import StringIO
            report_buffer = StringIO()

            with open(report_path, 'w') as f:
                # First write all content to buffer
                self._write_header(report_buffer)
                self._write_overall_performance(report_buffer)
                
                if self.crud_results:
                    self._write_crud_analysis(report_buffer)
                    
                self._write_indexing_analysis(report_buffer)
                self._write_recommendations(report_buffer)

                # Write buffer content to file
                f.write(report_buffer.getvalue())
                
                # Display to console
                print("\n" + "="*80)
                print("="*30 + " DATABASE BENCHMARK REPORT " + "="*30)
                print("="*80 + "\n")
                print(report_buffer.getvalue())
                print("="*80)
                print("="*30 + " END OF REPORT " + "="*30)
                print("="*80)

            print(f"\nGenerated comprehensive text report at {report_path}")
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
    def generate_report(self):
        """Generate all reports"""
        if not self.results:
            print("No benchmark results to report. Run benchmarks first.")
            return
        
        print("\n" + "="*60)
        print("GENERATING PERFORMANCE REPORTS".center(60))
        print("="*60)
        
        try:
            self.save_benchmark_data()
            self.generate_visual_reports()
            self.generate_text_report()
            
            print("\nReports generated successfully:")
            print(f"- CSV data files: {os.path.abspath(os.path.join(self.report_dir, 'csv_data'))}")
            print(f"- Graph images: {os.path.abspath(os.path.join(self.report_dir, 'graphs'))}")
            print(f"- Text report: {os.path.abspath(self.report_dir)}")
        except Exception as e:
            print(f"Error during report generation: {e}")
            raise
    
    def validate_schema(self):
        """Verify all required tables and columns exist"""
        try:
            # PostgreSQL validation
            with self.connections['postgresql'].cursor() as cursor:
                cursor.execute("""
                    ALTER TABLE users ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP
                """)
                self.connections['postgresql'].commit()
                
        except Exception as e:
            print(f"Schema validation failed: {e}")
            self.connections['postgresql'].rollback()
            raise

def display_menu():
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

def run_benchmark_tool():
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

if __name__ == "__main__":
    # Check if command line arguments are provided
    if len(os.sys.argv) > 1:
        # Command line mode
        parser = argparse.ArgumentParser(description="Database Benchmark Tool")
        parser.add_argument('--init', action='store_true', help="Initialize databases")
        parser.add_argument('--dataset-size', type=int, default=1000, help="Number of records to create")
        parser.add_argument('--all', action='store_true', help="Run all benchmarks")
        parser.add_argument('--select', action='store_true', help="Run SELECT benchmark")
        parser.add_argument('--join', action='store_true', help="Run JOIN benchmark")
        parser.add_argument('--aggregate', action='store_true', help="Run AGGREGATION benchmark")
        parser.add_argument('--index', action='store_true', help="Run INDEXING benchmark")
        parser.add_argument('--crud', action='store_true', help="Run CRUD operations benchmark")
        parser.add_argument('--iterations', type=int, default=5, help="Number of iterations")
        parser.add_argument('--report', action='store_true', help="Generate reports")
        
        args = parser.parse_args()
        
        benchmarker = DatabaseBenchmarker()
        
        try:
            if args.init:
                benchmarker.initialize_databases(args.dataset_size)
            
            if args.all or args.select:
                benchmarker.benchmark_query("Simple SELECT", benchmarker.select_operation, args.iterations)
            
            if args.all or args.join:
                benchmarker.benchmark_query("JOIN Query", benchmarker.join_operation, args.iterations)
            
            if args.all or args.aggregate:
                benchmarker.benchmark_query("Aggregation Query", benchmarker.aggregation_operation, args.iterations)
            
            if args.all or args.index:
                benchmarker.benchmark_query_with_index_toggle("Indexing Impact", benchmarker.select_operation, args.iterations)
            
            if args.all or args.crud:
                benchmarker.benchmark_crud_operations(args.iterations)
            
            if args.report:
                benchmarker.generate_report()
        
        except Exception as e:
            print(f"Error: {e}")
    else:
        # Interactive menu mode
        run_benchmark_tool()