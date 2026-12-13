#include <iostream>
#include <string>
#include <cctype>

using namespace std;

// Utility class to handle input validation and getting choices from the user
class Utility
{
public:
    static int get_int()
    {
        string s = get_string();
        for (char c : s)
            if (!isdigit(c))
                return -1;
        return stoi(s);
    }

    static string get_string()
    {
        string s;
        getline(cin, s);
        return s;
    }

    static int get_choice(string choices[], int n)
    {
        for (int i = 0; i < n; i++)
            cout << i + 1 << ". " << choices[i] << endl;

        int choice = get_int();
        if (choice < 1 || choice > n)
            return -1;
        return choice;
    }
};

// Frame class to represent a frame in the buffer
class Frame
{
public:
    int id;
    int timestamp;

    Frame() : id(-1), timestamp(-1) {}
    Frame(int id, int timestamp) : id(id), timestamp(timestamp) {}

    void display()
    {
        cout << "Frame(id=" << id << ", timestamp=" << timestamp << ")" << endl;
    }
};

class Node
{
public:
    Frame data;
    Node *next;
    Node *prev;

    Node(Frame data) : data(data), next(nullptr), prev(nullptr) {}
};

class CircularLinkedList
{
public:
    Node *tail;

    CircularLinkedList() : tail(nullptr) {}

    void insertAtTail(Frame data)
    {
        Node *newNode = new Node(data);
        if (!tail)
        {
            tail = newNode;
            tail->next = tail;
            tail->prev = tail;
        }
        else
        {
            newNode->next = tail->next;
            newNode->prev = tail;
            tail->next->prev = newNode;
            tail->next = newNode;
            tail = newNode;
        }
    }
};

class Buffer
{
public:
    CircularLinkedList frames;
    int totalTime;
    int timeIncrement;
    int numFrames;
    int frameSize;
    bool isPaused;
    Node *currentFrame;

    Buffer(int totalTime, int timeIncrement, int frameSize)
        : totalTime(totalTime), timeIncrement(timeIncrement), frameSize(frameSize), isPaused(false), currentFrame(nullptr)
    {
        numFrames = (totalTime / timeIncrement) + 1;
        for (int i = 0; i < numFrames; i++)
        {
            Frame frame(i + 1, i * timeIncrement);
            frames.insertAtTail(frame);
        }
        currentFrame = frames.tail->next;
    }

    void seekForward(int nFrames)
    {
        for (int i = 0; i < nFrames && currentFrame != frames.tail; i++)
        {
            currentFrame = currentFrame->next;
        }
    }

    void seekBackward(int nFrames)
    {
        for (int i = 0; i < nFrames && currentFrame != frames.tail->next; i++)
        {
            currentFrame = currentFrame->prev;
        }
    }

    void seekToStart()
    {
        currentFrame = frames.tail->next;
    }

    void seekToEnd()
    {
        currentFrame = frames.tail;
    }

    void pause()
    {
        isPaused = true;
    }

    void resume()
    {
        isPaused = false;
    }

    void stop()
    {
        currentFrame = frames.tail;
    }

    void displayCurrentFrame()
    {
        if (currentFrame)
        {
            currentFrame->data.display();
        }
        else
        {
            cout << "No current frame to display." << endl;
        }
    }

    void playFromHere()
    {
        if (isPaused)
        {
            cout << "Playback is paused." << endl;
            return;
        }
        Node *start = currentFrame;
        do
        {
            displayCurrentFrame();
            currentFrame = currentFrame->next;
        } while (currentFrame != start);
    }

    void displayFrames()
    {
        if (!frames.tail)
        {
            cout << "Buffer is empty." << endl;
            return;
        }
        Node *temp = frames.tail->next;
        do
        {
            temp->data.display();
            temp = temp->next;
        } while (temp != frames.tail->next);
    }

    static Buffer getBufferFromUser()
    {
        cout << "Enter total time: ";
        int totalTime = Utility::get_int();
        if (totalTime <= 0)
        {
            cout << "Invalid total time." << endl;
            return Buffer(0, 0, 0);
        }

        cout << "Enter time increment: ";
        int timeIncrement = Utility::get_int();
        if (timeIncrement <= 0 || timeIncrement > totalTime)
        {
            cout << "Invalid time increment." << endl;
            return Buffer(0, 0, 0);
        }

        cout << "Enter frame size: ";
        int frameSize = Utility::get_int();
        if (frameSize <= 0)
        {
            cout << "Invalid frame size." << endl;
            return Buffer(0, 0, 0);
        }

        return Buffer(totalTime, timeIncrement, frameSize);
    }
};

int main()
{
    cout << "Enter buffer details:" << endl;
    Buffer b = Buffer::getBufferFromUser();
    if (b.totalTime == 0)
    {
        return 0;
    }

    string choices[] = {
        "Seek Forward by n frames",
        "Seek Backward by n frames",
        "Seek to the start",
        "Seek to the end",
        "Play from here",
        "Display frames",
        "Pause",
        "Resume",
        "Stop",
        "Exit"};

    while (true)
    {
        cout << "Current frame: ";
        b.displayCurrentFrame();
        cout << endl;

        int choice = Utility::get_choice(choices, 10);
        if (choice == -1)
        {
            cout << "Invalid choice. Try again." << endl;
            continue;
        }

        switch (choice)
        {
        case 1:
            cout << "Enter number of frames to seek forward: ";
            b.seekForward(Utility::get_int());
            break;
        case 2:
            cout << "Enter number of frames to seek backward: ";
            b.seekBackward(Utility::get_int());
            break;
        case 3:
            b.seekToStart();
            break;
        case 4:
            b.seekToEnd();
            break;
        case 5:
            b.playFromHere();
            break;
        case 6:
            b.displayFrames();
            break;
        case 7:
            b.pause();
            break;
        case 8:
            b.resume();
            break;
        case 9:
            b.stop();
            break;
        case 10:
            return 0;
        default:
            cout << "Invalid choice." << endl;
        }
    }
}
