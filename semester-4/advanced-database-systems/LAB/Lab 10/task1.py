import multiprocessing 
# Join function for comparing chunks 
def nested_loop_join(chunk1, chunk2): 
    result = [] 
    for row1 in chunk1: 
        for row2 in chunk2: 
            if row1[0] == row2[0]: 
                result.append((row1, row2)) 
    return result 
# Parallel wrapper for nested loop join 
def parallel_nested_loop_join(relation1, relation2, num_processes):
    # Split relation1 into chunks
    chunk_size = len(relation1) // num_processes 
    chunks = [relation1[i:i + chunk_size] for i in range(0, len(relation1), chunk_size)] 
    # Create process pool and distribute work
    with multiprocessing.Pool(processes=num_processes) as pool: 
        results = pool.starmap(nested_loop_join, [(chunk, relation2) for chunk in chunks]) 
    # Combine results 
    return [pair for sublist in results for pair in sublist] 
# Main execution 
if __name__ == '__main__': 
    # Sample input data 
    relation1 = [(1, 'a'), (2, 'b'), (3, 'c')] 
    relation2 = [(1, 'x'), (3, 'y')] 
    # Number of parallel processes 
    num_processes = 2 
    # Perform join 
    result = parallel_nested_loop_join(relation1, relation2, num_processes) 
    # Print result 
    print("Join Result:") 
    for pair in result: 
        print(pair)