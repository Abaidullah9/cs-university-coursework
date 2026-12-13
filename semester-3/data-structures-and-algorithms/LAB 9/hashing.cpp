// we are going to make a hashing table and insert data into it without collision
// we will also delete and search data using key
#include <iostream>
#include <string>
using namespace std;
class HashTable
{
private:
    int *arr;
    int size;

public:
    HashTable() {}
    HashTable(int size)
    {
        this->size = size;
        arr = new int[size];
        for (int i = 0; i < size; i++)
        {
            arr[i] = -1;
        }
    }
    int hash(int key)
    {
        return key % size;
    }
    // make comments
    void insert(int key)
    {
        int index = hash(key);
        if (arr[index] == -1)
        {
            arr[index] = key;
        }
        else
        {
            int i = 1;
            while (arr[(index + i) % size] != -1)
            {
                i++;
            }
            arr[(index + i) % size] = key;
        }
    }
};