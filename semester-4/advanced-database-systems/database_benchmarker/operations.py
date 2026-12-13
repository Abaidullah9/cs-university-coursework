from datetime import datetime
import time
from typing import Dict, Any

class DatabaseOperations:
    def __init__(self, connectors):
        self.connectors = connectors
    
    def validate_schema(self):
        """Verify all required tables and columns exist"""
        try:
            with self.connectors.connections['postgresql'].cursor() as cursor:
                cursor.execute("""
                    ALTER TABLE users ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP
                """)
                self.connectors.connections['postgresql'].commit()
        except Exception as e:
            print(f"Schema validation failed: {e}")
            self.connectors.connections['postgresql'].rollback()
            raise
    
    def toggle_indexes(self, enable: bool):
        """Enable or disable indexes in databases that support it"""
        try:
            # SQL Server
            with self.connections['sqlserver'].cursor() as cursor:
                for index in ['idx_users_name', 'idx_users_email', 'idx_users_age', 
                            'idx_orders_user_id', 'idx_orders_product']:
                    table = 'users' if 'users' in index else 'orders'
                    if enable:
                        cursor.execute(f"ALTER INDEX {index} ON {table} REBUILD")
                    else:
                        cursor.execute(f"ALTER INDEX {index} ON {table} DISABLE")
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

  