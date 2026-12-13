import os
import pypyodbc  
import psycopg2
import pymongo
import redis
from pymongo import MongoClient
from typing import Dict, Any
import datetime

class DatabaseConnectors:
    def __init__(self):
        self.connections: Dict[str, Any] = {}
        self.setup_connections()
        
    def setup_connections(self):
        """Initialize connections to all databases"""
        try:
            # SQL Server
            self.connections['sqlserver'] = pypyodbc.connect(
                "DRIVER={SQL Server};SERVER=localhost\\SQL_INSTANCE;DATABASE=benchmark_db;Trusted_Connection=yes;"
            )
            
            # PostgreSQL
            self.connections['postgresql'] = psycopg2.connect(
                host='localhost', user='postgres', password='password', dbname='benchmark_db'
            )
            
            # MongoDB
            self.connections['mongodb'] = MongoClient('localhost', 27017)
            
            # Redis
            self.connections['redis'] = redis.Redis(host='localhost', port=6379, db=0)
            
        except Exception as e:
            print(f"Error establishing connections: {e}")
            raise
    
    def initialize_databases(self, dataset_size: int):
        """Initialize all databases with sample data"""
        self._initialize_sqlserver(dataset_size)
        self._initialize_postgresql(dataset_size)
        self._initialize_mongodb(dataset_size)
        self._initialize_redis(dataset_size)
    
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
