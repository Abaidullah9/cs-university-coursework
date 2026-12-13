#include <iostream>
#include <thread>
#include <mutex>
#include <condition_variable>
#include <sstream>
#include <cstring>
#include <chrono>
using namespace std;

const int SIZE = 100;
char bufferA[SIZE], bufferB[SIZE];

bool BufferA_is_ready = false;
bool BufferB_is_ready = false;
bool stopProgram = false;

mutex mtx;
condition_variable cv;

void process_data(char *buffer, string bufferName)
{
    stringstream ss(buffer);
    string word;

    cout << "\n[Consumer] Processing " << bufferName << endl;
    cout << "Words: ";

    while (ss >> word)
    {
        cout << "[" << word << "] ";
    }
    cout << endl;
}

void consumer()
{
    while (true)
    {
        unique_lock<mutex> lock(mtx);

        cv.wait(lock, []
                { return BufferA_is_ready || BufferB_is_ready || stopProgram; });

        if (stopProgram && !BufferA_is_ready && !BufferB_is_ready)
            break;

        if (BufferA_is_ready)
        {
            process_data(bufferA, "Buffer A");
            BufferA_is_ready = false;
        }
        else if (BufferB_is_ready)
        {
            process_data(bufferB, "Buffer B");
            BufferB_is_ready = false;
        }

        cv.notify_all();
    }
}

void producer()
{
    string input;
    bool useA = true;

    while (true)
    {
        cout << "\nEnter code (q to quit): ";
        getline(cin, input);

        if (input == "q")
        {
            lock_guard<mutex> lock(mtx);
            stopProgram = true;
            cv.notify_all();
            break;
        }

        unique_lock<mutex> lock(mtx);

        cv.wait(lock, [&]
                { return (useA && !BufferA_is_ready) ||
                         (!useA && !BufferB_is_ready); });

        if (useA)
        {
            strncpy(bufferA, input.c_str(), SIZE - 1);
            bufferA[SIZE - 1] = '\0';
            BufferA_is_ready = true;
            cout << "[Producer] Stored in Buffer A" << endl;
        }
        else
        {
            strncpy(bufferB, input.c_str(), SIZE - 1);
            bufferB[SIZE - 1] = '\0';
            BufferB_is_ready = true;
            cout << "[Producer] Stored in Buffer B" << endl;
        }

        useA = !useA; // Ping-Pong switch
        cv.notify_all();
        this_thread::sleep_for(chrono::milliseconds(50));
    }
}

int main()
{
    cout << "--- Double Buffering System ---" << endl;

    thread producerThread(producer);
    thread consumerThread(consumer);

    producerThread.join();
    consumerThread.join();

    cout << "\nProgram exited successfully." << endl;
    return 0;
}