Since your **NameNode** is missing from the `jps` list, HDFS is effectively "headless." This usually happens because the NameNode's metadata has become desynchronized from the DataNodes.

Follow these exact steps to perform a "clean reset" of your environment. 

### Step 1: Stop all services
Before fixing anything, ensure no partial processes are hanging in the background.
```bash
stop-all.sh
```
Check `jps` again to make sure everything is gone. If processes remain, use `kill -9 <PID>`.

---

### Step 2: Clear the Hadoop Data Folders
Hadoop stores its "brain" (metadata) and its "body" (data) in specific folders defined in your `hdfs-site.xml`. If these get out of sync, the NameNode won't start.

You need to find the paths for `dfs.namenode.name.dir` and `dfs.datanode.data.dir`. If you haven't customized them, they are usually inside your Hadoop installation folder or in `/tmp`.

**Delete the contents of these folders.** For a standard WSL/Linux setup, it often looks like this:
```bash
rm -rf /tmp/hadoop-abaid/*
```
*(Note: Replace `abaid` with your actual username if different.)*

---

### Step 3: Re-format the NameNode
This initializes a fresh file system.
```bash
hdfs namenode -format
```
**Watch the output:** Look for a line that says `Exiting with status 0`. If it says `status 1`, there is a configuration error in your XML files.

---

### Step 4: Restart and Verify
Now, bring the cluster back up:
```bash
start-all.sh
```
Wait about 10 seconds, then run:
```bash
jps
```



**You must see all five processes now.**

---

### Step 5: Restore your Files
Because formatting deletes everything in HDFS, you must recreate your folders and re-upload your scripts/data:

1.  **Create folder:** `hdfs dfs -mkdir -p /user/hadoop/week2/input`
2.  **Upload files:** `hdfs dfs -put mapper_advanced.py reducer_advanced.py your_data.txt /user/hadoop/week2/input/`
3.  **Run Job:** Use the `hadoop jar` command you used previously.

**Did the NameNode stay running this time after you ran `jps`?**