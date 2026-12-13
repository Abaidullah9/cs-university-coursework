import heapq 
import multiprocessing 
# Function to sort a chunk 
def sort_chunk(chunk): 
    return sorted(chunk) 
# Function to merge sorted chunks using a min-heap 
def merge_sorted_chunks(chunks): 
    return list(heapq.merge(*chunks)) 
# Function to split data, sort in parallel, then merge 
def parallel_external_sort(data, num_processes): 
    chunk_size = len(data) // num_processes 
    chunks = [data[i:i + chunk_size] for i in range(0, len(data), chunk_size)] 
    pool = multiprocessing.Pool(num_processes) 
    sorted_chunks = pool.map(sort_chunk, chunks) 
    pool.close() 
    pool.join() 
    return merge_sorted_chunks(sorted_chunks) 
# Main block to execute the sort 
if __name__ == '__main__': 
    data = [45, 32, 67, 12, 89, 1, 24, 78, 56, 99, 11, 34] 
    num_processes = 4 
    sorted_data = parallel_external_sort(data, num_processes) 
    print("Sorted Data:") 