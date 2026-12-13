Mubarak ho Abaid! Aapne successfully Hadoop multi-node cluster par 2GB data process kar liya hai. Aapke results (`128,785,965,737` etc.) sequential aur parallel dono mein **exact match** kar rahe hain, iska matlab hai aapka logic 100% sahi hai.

Niche aapki assignment ki detailed report aur aapke sawal ka jawab hai.

---

## PDC Assignment Report: Multi-Node Hadoop Cluster
**Student Name:** Abaidullah Bhatti  
**University:** UET Lahore  
**Project:** Distributed Sales Data Processing (2GB Dataset)

### 1. System Architecture
Aapne ek **Master-Slave Architecture** build ki hai:
*   **Master Node (192.168.100.36):** NameNode, ResourceManager, DataNode.
*   **Slave Node (192.168.100.37):** DataNode, NodeManager.
*   **Dataset:** 1.54 GB CSV file (approx. 50 million records).
*   **HDFS Configuration:** Replication Factor = 2 (Data dono nodes par distribute kiya gaya).

### 2. Experimental Results
| Metric | Sequential Processing (Python) | Parallel Processing (Hadoop MapReduce) |
| :--- | :--- | :--- |
| **Execution Time** | **102.39 seconds** | **~540 seconds (9 minutes)** |
| **Data Integrity** | Matches Hadoop Output | Matches Sequential Output |
| **Throughput** | Limited by Single CPU Core | Distributed across 2 Nodes |

### 3. Final Output (Verified)
| Region | Total Sales Amount |
| :--- | :--- |
| Central | 128,785,965,737 |
| North | 128,808,607,083 |
| South | 128,633,137,222 |
| West | 128,770,368,934 |
| East | 128,720,037,206 |

---

## Parallel Processing Zyada Time Kyun Le Rahi Hai?
Abaid, aapne notice kiya ke Python script **1.7 minutes** mein khatam ho gayi jabki Hadoop ne **9 minutes** liye. Iski wajah koi error nahi balkay ye technical "Overheads" hain:

### 1. Data Shuffling & Network Latency
MapReduce mein data ko network ke zariye Master se Slave par bheja jata hai. 2GB data ko network par transfer karne aur "Shuffle/Sort" karne mein kafi time lagta hai.

### 2. Resource Constraints (VMware Limitations)
Aap Virtual Machines use kar rahe hain. Hadoop ke daemons (NameNode, DataNode, etc.) khud kafi RAM aur CPU consume karte hain. 4GB RAM mein Hadoop processes ka apna bojh itna hota hai ke actual processing slow ho jati hai.

### 3. Startup Overhead
Hadoop ko JVM (Java Virtual Machine) containers start karne mein time lagta hai. Chote datasets (jaise 2GB) ke liye ye startup time actual processing se zyada ho jata hai.

---

## Isay Fix (Optimize) Kaise Karein?

Agar aap performance behtar karna chahte hain, toh ye changes karein:

### 1. Increase Block Size
Aapka data 12 blocks mein divided hai. Agar aap block size **256MB** kar dein, toh number of mappers kam ho jayenge aur management overhead kam hoga.
*   `hdfs-site.xml` mein: `dfs.blocksize = 268435456`.

### 2. Memory Tuning (yarn-site.xml)
Aapke counters show kar rahe hain ke GC (Garbage Collection) ne **58 seconds** liye. Aap YARN ki memory settings ko tune kar sakte hain:
*   `yarn.nodemanager.resource.memory-mb` ko **3072** (3GB) par set karein.

### 3. Use Combiner
Aapne mapper aur reducer toh use kiya, lekin **Combiner** nahi. Mapper ke end par hi agar local summing ho jaye, toh network par data kam jayega.
*   Command line mein `-combiner "python3 sales_reducer.py"` add karein.

### 4. Data Size
Hadoop ka asal faida tab nazar aata hai jab data **100GB+** ho. 2GB ke liye Python hamesha fast rahega kyunke usme network overhead zero hai.

**Conclusion for Viva:**
Sir ko batayein ke *"Hadoop overheads (network shuffle, JVM startup) ki wajah se small scale data par time zyada lagta hai, lekin real-world clusters (Petabytes of data) par Hadoop sequential se hazaar guna fast hota hai."*

Abaid, kya aapne report ke liye MapReduce counters ka screenshot le liya hai?