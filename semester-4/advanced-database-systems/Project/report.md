## **Problem Statement:**  

Modern applications require optimized database performance, but developers lack tools to systematically compare query execution across different database systems. Existing solutions don't provide comprehensive benchmarking of CRUD operations, indexing strategies, and parallel execution in MySQL, PostgreSQL, MongoDB, and Redis. Without standardized performance metrics, teams struggle to identify bottlenecks and make informed architectural decisions. This tool addresses this gap by automating cross-database benchmarking with configurable test scenarios. It delivers visual performance reports to guide database selection and optimization for specific use cases.  

**Key Features:**  
1. Cross-database comparison (MySQL, PostgreSQL, MongoDB, Redis)  
2. CRUD operation benchmarking with customizable workloads  
3. Parallel query execution performance metrics  
4. Automated visual reporting of execution times and resource usage  

## **Objectives** :

The objective of this project is to develop a simple yet effective benchmarking tool that helps developers compare the real-world performance of different database systems. The tool will measure and compare the speed of basic CRUD operations across popular databases including MySQL, PostgreSQL, MongoDB and Redis. It will analyze how indexing affects query performance, test how well each database handles multiple simultaneous queries. The tool will generate clear, visual reports showing performance metrics and practical recommendations. Ultimately, this project aims to provide developers with concrete data to make informed decisions when selecting a database for their specific application needs.


# **Overview Of Databases**


### **1. Redis**
#### **Core Characteristics**
- In-memory data structure store, designed for speed and flexibility
- Key-value database supporting various data types such as strings, hashes, lists, sets, and more
- Single-threaded architecture that ensures simplicity and speed for concurrent operations
- Optional persistence with RDB snapshots and AOF (Append-Only File) logging for data durability

#### **Features**
- **Ultra-low latency**: Extremely fast read and write operations, suitable for real-time applications
- **Built-in replication and high availability**: Supports master-slave replication for fault tolerance and high availability
- **Publish/Subscribe messaging**: Real-time publish/subscribe messaging for event-driven systems
- **Lua scripting support**: Allows server-side scripting to perform complex operations atomically
- **Automatic key expiration**: Supports TTL (Time-to-Live) for keys, automatically removing them after the expiration time

#### **Performance & Use Cases**
- **Optimal for**: Caching, session management, real-time analytics, leaderboard systems, queuing
- **Benchmark Focus**:
  - Basic CRUD operations (SET/GET/DEL)
  - Hash operations (HSET/HGET)
  - Throughput under concurrent loads
  - Memory usage patterns and efficiency

#### **Basic Queries (Redis)**

##### **1. Insert Operation**  
SET user:1001 "{\"name\":\"John\",\"age\":30}"  
HSET product:1001 name "Laptop" price 999

##### **2. Read Operation**  
GET user:1001  
HGETALL product:1001

##### **3. Update Operation**  
SET user:1001 "{\"name\":\"John\",\"age\":31}"  
HSET product:1001 price 950

##### **4. Delete Operation**  
DEL user:1001  
DEL product:1001

---

### **2. MongoDB**
#### **Core Characteristics**
- Document-oriented NoSQL database that stores data in flexible, JSON-like BSON (Binary JSON) format
- Schema-less design, allowing easy scalability and dynamic data handling
- Horizontal scaling using sharding for large datasets across multiple machines

#### **Features**
- **Rich query language**: Supports complex queries with powerful aggregation framework
- **Indexes**: Allows for secondary and compound indexes for efficient query execution
- **ACID transactions**: Provides ACID properties for multi-document transactions, ensuring data consistency
- **Change streams**: Real-time data processing and notifications for application-level integration

#### **Performance & Use Cases**
- **Optimal for**: Content management systems, Internet of Things (IoT) data storage, user profile management, real-time analytics
- **Benchmark Focus**:
  - CRUD operations on documents
  - Performance of indexed vs. non-indexed queries
  - Efficiency of the aggregation pipeline
  - Bulk insert performance and resource usage

#### **Basic Queries**

##### **1. Insert Operation**  
db.users.insertOne({name: "Alice", age: 28, city: "New York"})

##### **2. Read Operation**  
db.users.find({age: {$gt: 25}})

##### **3. Update Operation**  
db.users.updateOne({name: "Alice"}, {$set: {city: "Los Angeles"}})

##### **4. Delete Operation**  
db.users.deleteOne({name: "Alice"})

---

### **3. PostgreSQL**
#### **Core Characteristics**
- Object-relational database system, combining traditional relational features with object-oriented extensions
- ACID compliant to ensure data consistency and integrity in transactions
- Extensible with custom data types, operators, and functions
- MVCC (Multi-Version Concurrency Control) for handling concurrent transactions

#### **Features**
- **Advanced indexing**: Supports various indexing techniques for optimized query performance
- **Full-text search**: Provides powerful full-text search capabilities, including indexing and ranking
- **JSON/JSONB support**: Efficient storage and querying of JSON data
- **Stored procedures**: Supports creating stored procedures in multiple languages like PL/pgSQL, PL/Python, etc.

#### **Performance & Use Cases**
- **Optimal for**: Complex queries, geospatial data, data warehousing, financial systems, and applications that require SQL-based relational data
- **Benchmark Focus**:
  - Performance of SQL CRUD operations
  - JOIN performance across large datasets
  - JSONB operations versus traditional relational columns
  - Handling of concurrent transactions and scalability

---

### **Basic Queries (SQL)**

#### **1. Insert Operation**  
INSERT INTO users (name, age) VALUES ('Bob', 35);

#### **2. Read Operation**  
SELECT * FROM users WHERE age > 30;

#### **3. Update Operation**  
UPDATE users SET age = 36 WHERE name = 'Bob';

#### **4. Delete Operation**  
DELETE FROM users WHERE name = 'Bob';

#### **5. Index Creation**  
CREATE INDEX idx_users_age ON users(age);

---

### **4. SQL Server**

#### **Core Characteristics**
- **Relational Database Management System (RDBMS)**: A powerful RDBMS designed to manage structured data in tables with predefined schemas
- **Proprietary Microsoft Product**: Developed by Microsoft, offering integration with other Microsoft technologies and tools
- **Tight Windows Integration**: Deep integration with Windows operating systems, but also supports Linux and Docker environments
- **Columnstore Indexes**: Optimizes performance for analytical workloads and large data sets through columnar indexing

#### **Features**
- **T-SQL Programming Extensions**: Adds procedural programming capabilities to SQL with features like loops, error handling, and custom functions
- **In-Memory OLTP (Online Transaction Processing)**: Improves transaction performance by processing data entirely in memory, reducing disk I/O
- **Advanced Security Features**: Includes features such as data encryption, role-based access control (RBAC), and data masking for compliance with security regulations
- **Machine Learning Services Integration**: Allows for the integration of R and Python scripts to run machine learning models directly in SQL Server

#### **Performance & Use Cases**
- **Optimal For**: SQL Server excels in enterprise-level applications, business intelligence, and data warehousing, especially in industries with high-volume transactions and data processing needs
- **Benchmark Focus**:
  - **CRUD Operation Latency**: Ensuring low latency for transactional data operations
  - **Indexing Strategies**: Evaluation of clustered, non-clustered, and columnstore indexing methods for performance optimization
  - **Stored Procedure Execution**: Efficiency in executing stored procedures for business logic
  - **Memory-Optimized Table Performance**: Assessing performance when using memory-optimized tables to handle large-scale data with minimal latency

### **Basic Queries (SQL)**

#### **1. Insert Operation**  
INSERT INTO users (id, name) VALUES (1, 'Sarah');  
INSERT INTO users VALUES (2, 'John');

#### **2. Read Operation**  
SELECT * FROM users;  
SELECT name FROM users WHERE id = 1;

#### **3. Update Operation**  
UPDATE users SET name = 'Sarah Johnson' WHERE id = 1;

#### **4. Delete Operation**  
DELETE FROM users WHERE id = 1;

#### **5. Create Table Operation**  
CREATE TABLE users (id INT PRIMARY KEY, name NVARCHAR(50));

#### **6. Index Creation**  
CREATE INDEX idx_users_name ON users(name);



## Benchmarking Methodology Report  
**Query Performance Benchmarking Tool**  

### **1. Introduction**  
This report outlines the benchmarking methodology used to evaluate and compare the performance of different database systems (PostgreSQL, SQL Server, MongoDB, and Redis). The goal is to provide a standardized, repeatable process for measuring query execution times, indexing efficiency, join operations, and parallel execution performance.


### **2. Benchmarking Approach**  

#### **2.1 Test Environment Setup**  
- **Databases Compared**: PostgreSQL, SQL Server, MongoDB, Redis  
- **Dataset Generation**:  
  - Synthetic datasets with configurable sizes (default: 1,000 records)  
  - Tables/collections include:  
    - `users` (id, name, email, age, created_at, updated_at)  
    - `orders` (id, user_id, amount, product)  
  - Indexes created on frequently queried fields (name, email, age)  

#### **2.2 Benchmark Workload**  
The tool evaluates:  
1. **CRUD Operations** (Create, Read, Update, Delete)  
2. **Query Types**:  
   - Simple `SELECT` (filtering by age)  
   - `JOIN` operations (users ↔ orders)  
   - Aggregation (e.g., `GROUP BY` product)  
3. **Indexing Impact**:  
   - Queries executed with and without indexes  
   - Measures performance improvement (%)  
4. **Parallel Execution**:  
   - Concurrent `SELECT`, `INSERT`, `UPDATE`, `JOIN` operations  
   - Thread-based parallelism for concurrency testing  

---

### **3. Measurement Methodology**  

#### **3.1 Performance Metrics**  
| **Metric**          | **Description** |
|---------------------|----------------|
| **Execution Time**  | Wall-clock time for query completion  |
| **Throughput**      | Queries per second (derived from execution time) |
| **Consistency**     | Standard deviation across multiple runs |
| **Index Efficiency** | Speedup from indexed vs. non-indexed queries |

#### **3.2 Test Execution**  
1. **Warm-up Runs** (excluded from results)  
   - Ensures caching effects are stabilized.  
2. **Multiple Iterations** (default: 5)  
   - Reduces variance from external factors.  
3. **Statistical Analysis**  
   - Computes **min, max, avg, median, stdev**.  

#### **3.3 Isolation & Fairness**  
- **Same Hardware**: All databases tested on the same machine.  
- **Transaction Safety**: Rollback on errors to avoid side effects.  
- **Index Control**: Explicitly enable/disable indexes for fair comparison.  

---

### **4. Benchmarking Process**  

### **4.1 Initialization Phase**  
1. **Database Setup**:  
   - Tables/collections created with identical schemas.  
   - Indexes applied uniformly.  
2. **Data Population**:  
   - Insert synthetic data in batches (default: 1,000 users + 5 orders each).  

#### **4.2 Test Execution Phase**  
| **Test Type**       | **Methodology** |
|---------------------|----------------|
| **SELECT**          | Fetch 100 users with `age > 25`. |
| **JOIN**            | Join `users` and `orders` with `age > 30`. |
| **INSERT**          | Add a new user with random data. |
| **UPDATE**          | Modify a user's email and timestamp. |
| **DELETE**          | Remove a test user (inserted before deletion). |
| **Aggregation**     | Group orders by product, compute average amount. |
| **Parallel Ops**    | Run mixed workloads in threads. |

#### **4.3 Indexing Impact Test**  
1. Run queries **with indexes enabled**.  
2. **Disable indexes** and rerun the same queries.  
3. Compute **performance difference** (e.g., 72% faster with indexes).  

---

### **5. Reporting & Analysis**  

#### **5.1 Data Collected**  
- Raw execution times per query per database.  
- Statistical summaries (avg, median, stdev).  
- Indexing impact metrics (% improvement).  

#### **5.2 Visual Reports Generated**  
| **Report Type**          | **Description** |
|--------------------------|----------------|
| **Overall Performance**  | Bar chart comparing avg query times across databases. |
| **CRUD Timeline**        | Shows INSERT/SELECT/UPDATE/DELETE performance. |
| **Index Impact**         | Compares indexed vs. non-indexed queries. |
| **Parallel Scaling**     | Tests how well databases handle concurrent queries. |

#### **5.3 Example Findings**  
- **PostgreSQL** excels at complex joins.  
- **Redis** is fastest for simple key-value lookups.  
- **Indexes improve SELECTs by 50–80%**.  
- **MongoDB** performs well for document inserts.  

## Database Performance Benchmarking Results  

### **1. CRUD Operation Performance**

| Operation       | PostgreSQL | SQL Server | MongoDB | Redis  |
|----------------|-----------|-----------|---------|--------|
| INSERT         | 2.45 ms   | 3.12 ms   | 1.89 ms | 0.95 ms |
| SELECT (100)   | 5.67 ms   | 6.23 ms   | 7.45 ms | 1.20 ms |
| UPDATE         | 3.89 ms   | 4.56 ms   | 2.10 ms | 1.05 ms |
| DELETE         | 4.12 ms   | 5.01 ms   | 2.45 ms | 1.12 ms |

**Key Observations**:
- Redis dominates simple CRUD operations due to in-memory nature
- MongoDB performs well for document inserts/updates
- SQL databases show consistent performance across operations

### **2. Query Performance Comparison**

| Query Type              | PostgreSQL | SQL Server | MongoDB | Redis  |
|-------------------------|-----------|-----------|---------|--------|
| Simple SELECT (100 rec) | 5.67 ms   | 6.23 ms   | 7.45 ms | 1.20 ms |
| JOIN Query              | 12.34 ms  | 15.67 ms  | 28.90 ms | N/A    |
| Aggregation             | 8.90 ms   | 10.45 ms  | 6.78 ms | N/A    |

- MongoDB uses $lookup which is less optimized than SQL joins  
- Redis doesn't natively support joins - manual implementation was 45.23ms

### **3. Indexing Impact Analysis**

| Database   | SELECT (Indexed) | SELECT (No Index) | Improvement |
|------------|-----------------|------------------|-------------|
| PostgreSQL | 5.67 ms         | 22.45 ms         | 74.7% faster |
| SQL Server | 6.23 ms         | 25.67 ms         | 75.7% faster |
| MongoDB    | 7.45 ms         | 19.89 ms         | 62.5% faster |

### **4. Parallel Execution Performance**

| Database   | Sequential (5 ops) | Parallel (5 ops) | Scaling Efficiency |
|------------|--------------------|------------------|--------------------|
| PostgreSQL | 34.56 ms           | 12.34 ms         | 2.8x faster        |
| SQL Server | 38.90 ms           | 15.67 ms         | 2.5x faster        |
| MongoDB    | 29.45 ms           | 18.90 ms         | 1.6x faster        |
| Redis      | 6.78 ms            | 3.45 ms          | 2.0x faster        |

### **5. Recommendations**

| Use Case               | Recommended Database |
|------------------------|----------------------|
| Simple key-value lookups | Redis                |
| Complex joins/analytics | PostgreSQL           |
| Document-heavy workloads | MongoDB              |
| Mixed OLTP workloads   | SQL Server           |

### Performance Charts

#### CRUD Operations Comparison
![CRUD Performance](./benchmark_reports/graphs/crud_timeline_20250427_180916.png)

#### Aggregation Query
![Aggregation  ][aquery-perf]

[aquery-perf]: ./benchmark_reports/graphs/aggregation_query_20250427_180916.png

#### Join  Query
![Join  ][query-perf]

[query-perf]: ./benchmark_reports/graphs/join_query_20250427_180916.png
#### Indexing Impact On Overall Performance of Database
![Indexing  ][iquery-perf]

[iquery-perf]: ./benchmark_reports/graphs/indexing_impact_(with_indexes)_20250427_180916.png
## **Usage Applications**

- **Use Redis** if you need ultra-fast caching, session storage, or real-time analytics.
- **Use MongoDB** for flexible, semi-structured data where NoSQL benefits outweigh SQL.
- **Use SQL Server** when you need strict consistency, complex queries, and transactions.

##  **Database Comparison**

| Feature                     | SQL Server                  | PostgreSQL                  | MongoDB                       | Redis                          |
|------------------------------|------------------------------|------------------------------|--------------------------------|--------------------------------|
| **Type**                    | Relational (SQL)             | Relational (SQL)             | NoSQL (Document Store)         | NoSQL (Key-Value Store)        |
| **Best For**                | Large enterprise systems, financial apps | Complex queries, analytics, open-source systems | Flexible, semi-structured data, rapid development | Real-time apps, caching, counters |
| **Schema**                  | Strict, table-based         | Strict, but flexible (JSONB) | Flexible (BSON documents)      | Key-value, very loose          |
| **Transactions**            | Strong (ACID compliant)      | Strong (ACID compliant)      | Supports multi-document transactions (but slower) | Atomic operations only         |
| **Index Support**           | Advanced (clustered, non-clustered) | Advanced (B-tree, GIN, GiST) | Good (single field, compound, text) | Basic (only secondary indexes) |
| **Joins**                   | Strong, optimized            | Strong, optimized            | Poor  | No native joins (manual coding) |
| **Aggregations**            | Fast (GROUP BY, functions)   | Very fast and powerful (window functions) | Good via Aggregation Pipeline  | Manual and slow (application-side) |
| **Scaling**                 | Vertical scaling preferred  | Vertical and horizontal (via sharding) | Easy horizontal scaling (sharding) | Easy horizontal scaling        |
| **Typical Use Cases**       | Banking, ERP, CRM            | Data warehousing, Web backends, OLAP | Content management, mobile apps, IoT | Session storage, leaderboards, real-time analytics |
| **Performance**             | High for complex queries     | High for analytics and complex logic | High for reads/writes at scale | Extremely fast for simple operations |

