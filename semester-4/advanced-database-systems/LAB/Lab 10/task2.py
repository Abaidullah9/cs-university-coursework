import multiprocessing 
from collections import defaultdict

def build_hash_table(relation): 
    hash_table = defaultdict(list) 
    for row in relation: 
        hash_table[row[0]].append(row) 
    return hash_table 

def hash_join_worker(chunk, hash_table): 
    result = [] 
    for row in chunk: 
        if row[0] in hash_table: 
            for matched_row in hash_table[row[0]]: 
                result.append((row, matched_row)) 
    return result 

def parallel_hash_join(relation1, relation2, num_processes): 
    hash_table = build_hash_table(relation2) 
    chunk_size = len(relation1) // num_processes 
    chunks = [relation1[i:i + chunk_size] for i in range(0, len(relation1), chunk_size)] 
    with multiprocessing.Pool(processes=num_processes) as pool: 
        results = pool.starmap(hash_join_worker, [(chunk, hash_table) for chunk in chunks]) 
    return [pair for sublist in results for pair in sublist] 

if __name__ == '__main__': 
    relation1 = [(1, 'a'), (2, 'b'), (3, 'c')] 
    relation2 = [(1, 'x'), (3, 'y')] 
    num_processes = 2 
    result = parallel_hash_join(relation1, relation2, num_processes) 
 
    print("Hash Join Result:") 
    for pair in result: 
        print(pair)