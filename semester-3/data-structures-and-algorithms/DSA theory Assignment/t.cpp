#include <iostream>
#include <chrono>
using namespace std;

// Custom swap function
template <typename T>
void customSwap(T& a, T& b) {
    T temp = a;
    a = b;
    b = temp;
}

// Custom function to find the maximum element in an array
int findMax(const int arr[], int n) {
    int maxVal = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] > maxVal) {
            maxVal = arr[i];
        }
    }
    return maxVal;
}

// Custom function to find the minimum element in an array
int findMin(const int arr[], int n) {
    int minVal = arr[0];
    for (int i = 1; i < n; i++) {
        if (arr[i] < minVal) {
            minVal = arr[i];
        }
    }
    return minVal;
}

// Sorting Algorithms
void bubbleSort(int arr[], int n) {
    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                customSwap(arr[j], arr[j + 1]);
            }
        }
    }
}

void insertionSort(int arr[], int n) {
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
}

void selectionSort(int arr[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int minIndex = i;
        for (int j = i + 1; j < n; j++) {
            if (arr[j] < arr[minIndex]) {
                minIndex = j;
            }
        }
        if (minIndex != i) {
            customSwap(arr[i], arr[minIndex]);
        }
    }
}

void heapify(int arr[], int n, int i) {
    int largest = i;
    int left = 2 * i + 1;
    int right = 2 * i + 2;
    if (left < n && arr[left] > arr[largest]) largest = left;
    if (right < n && arr[right] > arr[largest]) largest = right;
    if (largest != i) {
        customSwap(arr[i], arr[largest]);
        heapify(arr, n, largest);
    }
}

void heapSort(int arr[], int n) {
    for (int i = n / 2 - 1; i >= 0; i--) heapify(arr, n, i);
    for (int i = n - 1; i >= 0; i--) {
        customSwap(arr[0], arr[i]);
        heapify(arr, i, 0);
    }
}

void countingSort(int arr[], int n) {
    int max = findMax(arr, n);
    int min = findMin(arr, n);
    int range = max - min + 1;

    int* count = new int[range]();
    int* output = new int[n];

    for (int i = 0; i < n; i++) count[arr[i] - min]++;
    for (int i = 1; i < range; i++) count[i] += count[i - 1];
    for (int i = n - 1; i >= 0; i--) {
        output[count[arr[i] - min] - 1] = arr[i];
        count[arr[i] - min]--;
    }
    for (int i = 0; i < n; i++) arr[i] = output[i];

    delete[] count;
    delete[] output;
}

void merge(int arr[], int l, int m, int r) {
    int n1 = m - l + 1;
    int n2 = r - m;
    int* L = new int[n1];
    int* R = new int[n2];

    for (int i = 0; i < n1; i++) L[i] = arr[l + i];
    for (int j = 0; j < n2; j++) R[j] = arr[m + 1 + j];

    int i = 0, j = 0, k = l;
    while (i < n1 && j < n2) arr[k++] = (L[i] <= R[j]) ? L[i++] : R[j++];
    while (i < n1) arr[k++] = L[i++];
    while (j < n2) arr[k++] = R[j++];

    delete[] L;
    delete[] R;
}

void mergeSort(int arr[], int l, int r) {
    if (l < r) {
        int m = l + (r - l) / 2;
        mergeSort(arr, l, m);
        mergeSort(arr, m + 1, r);
        merge(arr, l, m, r);
    }
}

int partition(int arr[], int low, int high) {
    int pivot = arr[high];
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (arr[j] < pivot) customSwap(arr[++i], arr[j]);
    }
    customSwap(arr[i + 1], arr[high]);
    return i + 1;
}

void quickSort(int arr[], int low, int high) {
    if (low < high) {
        int pi = partition(arr, low, high);
        quickSort(arr, low, pi - 1);
        quickSort(arr, pi + 1, high);
    }
}

// Helper function to measure execution time
void measureSortingTime(void (*sortFunc)(int[], int), int arr[], int n, const string& sortName) {
    int* tempArr = new int[n];
    for (int i = 0; i < n; i++) tempArr[i] = arr[i];

    auto start = chrono::high_resolution_clock::now();
    sortFunc(tempArr, n);
    auto end = chrono::high_resolution_clock::now();

    chrono::duration<double> duration = end - start;
    cout << sortName << " (" << n << " elements): "
         << chrono::duration_cast<chrono::milliseconds>(duration).count() << " ms" << endl;

    delete[] tempArr;
}

int main() {
    int sizes[] = {1000, 2000, 3000, 4000, 5000, 10000, 20000, 40000, 80000, 160000, 250000, 500000};
    int numSizes = sizeof(sizes) / sizeof(sizes[0]);

    for (int i = 0; i < numSizes; i++) {
        int n = sizes[i];
        int* arr = new int[n];

        // Fill the array with sorted data
        for (int j = 0; j < n; j++) {
            arr[j] = j + 1;
        }

        // Measure sorting times and display output
        measureSortingTime(bubbleSort, arr, n, "Bubble Sort");
        measureSortingTime(insertionSort, arr, n, "Insertion Sort");
        measureSortingTime(selectionSort, arr, n, "Selection Sort");
        measureSortingTime(heapSort, arr, n, "Heap Sort");
        measureSortingTime(countingSort, arr, n, "Counting Sort");
        measureSortingTime([](int a[], int size) { mergeSort(a, 0, size - 1); }, arr, n, "Merge Sort");
        measureSortingTime([](int a[], int size) { quickSort(a, 0, size - 1); }, arr, n, "Quick Sort");

        delete[] arr;
    }

    return 0;
}
