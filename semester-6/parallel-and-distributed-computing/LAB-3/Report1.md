## Technical Report: Distributed Data Processing on a Multi-Node Hadoop Cluster

**Student 1:** Abaidullah Bhatti 2023-CS-713
**Student 2:** Hashir Ahmad      2023-CS-716
**Student 3:** Abdul Rehman      2023-CS-721
**Institution:** University of Engineering and Technology (UET), Lahore  
**Course:** PDC Lab Assignment  
**Date:** May 5, 2026

---

### 1. Summary
This project demonstrates the successful implementation and configuration of a two-node Apache Hadoop cluster within a virtualized environment. The primary objective was to process a large-scale sales dataset (approximately 2GB) using the MapReduce framework to calculate regional sales totals. The report details the transition from a single-node setup to a functional multi-node architecture, the resolution of network and configuration conflicts, and a performance comparison between sequential and parallel processing.

---

### 2. System Architecture & Configuration

#### 2.1 Hardware and Virtualization
*   **Virtualization Platform:** VMware Workstation.
*   **Master Node:** 192.168.100.36.
*   **Slave Node:** 192.168.100.37.
*   **Operating System:** Ubuntu Linux.

#### 2.2 Hadoop Service Distribution
The cluster was configured in a Master-Worker topology where the Master also participated in data storage:
*   **Master Services:** NameNode, ResourceManager, SecondaryNameNode, DataNode, NodeManager.
*   **Slave Services:** DataNode, NodeManager.
*   **HDFS Configuration:** The replication factor was set to **2**, ensuring each data block was stored on both the Master and Slave nodes for high availability and parallel access.
![alt text](image.png)
![alt text](image-1.png)
![alt text](image-2.png)
#### 2.3 Network Optimization
To ensure proper cluster communication, the `/etc/hosts` file was manually configured to map hostnames to static IPs. A critical fix involved commenting out the loopback IP (`127.0.1.1`) to prevent NameNode resolution errors and ensure the DataNodes could register via the external network interface.

---

### 3. Data Processing Methodology

#### 3.1 Dataset Generation
A 2GB sales dataset (`sales_data_2GB.csv`) was generated containing approximately 50,000,000 records. Each record included fields for region (Central, North, South, West, East) and sales amount.

#### 3.2 Hadoop Streaming Job
The processing logic was implemented in Python using the Hadoop Streaming utility:
*   **Mapper (`sales_mapper.py`):** Parsed the CSV input and emitted `(Region, SalesAmount)` pairs.
*   **Reducer (`sales_reducer.py`):** Aggregated the values for each key (Region) to produce the final sum.
*   **Job Execution:** The job utilized 4 reduce tasks to parallelize the aggregation phase.
![alt text](image-3.png)
![alt text](image-4.png)
---

### 4. Experimental Results & Analysis

#### 4.1 Output Verification
The results from the Hadoop MapReduce job perfectly matched the results from the sequential Python script, validating the distributed logic:

| Region | Total Sales Amount (Calculated) |
| :--- | :--- |
| **Central** | 128,785,965,737 |
| **North** | 128,808,607,083 |
| **South** | 128,633,137,222 |
| **West** | 128,770,368,934 |
| **East** | 128,720,037,206 |

#### 4.2 Performance Comparison
*   **Sequential Time:** 102.39 seconds.
![alt text](image-5.png)
*   **Parallel Time (Hadoop):** ~540 seconds (9 minutes).

**Critical Analysis of Performance:**
The parallel execution took significantly longer than the sequential run due to the following factors:
1.  **Framework Overhead:** Hadoop requires time for JVM startup, resource allocation by the ResourceManager, and job initialization.
2.  **Data Shuffling:** Moving data across the virtual network between the Master and Slave nodes introduces latency not present in local sequential reads.
3.  **Resource Contention:** Running multiple Java daemons (NameNode, DataNode, YARN) on virtual machines with limited RAM (4GB) creates a high memory burden, leading to significant Garbage Collection (GC) time (recorded at 58.5 seconds).

---

### 5. Troubleshooting and Fixes
*   **Option Ordering:** Corrected the Hadoop Streaming command by placing generic options (like `-files`) before command-specific options.
*   **Metadata Sync:** Fixed "0 Datanodes running" errors by clearing the `/usr/local/hadoop/data/` directories and reformatting the NameNode after cluster configuration changes.
*   **Slave Connectivity:** Synchronized XML configuration files (`core-site.xml`, `hdfs-site.xml`, `yarn-site.xml`) across both nodes to ensure the Slave could properly communicate with the Master.

---

### 6. Conclusion
The assignment successfully demonstrated the principles of Parallel and Distributed Computing. While sequential processing was faster for this specific 2GB dataset, the multi-node cluster is now correctly configured to scale for petabyte-level data where distributed storage and processing become a mechanical necessity.