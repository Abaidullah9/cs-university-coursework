#include <iostream>
#include <string>

using namespace std;

// Utility class to handle input validation and getting choices from the user
class Utility {
public:
    // static method to get int from the user with input validation
    static int get_int() {
        string s = get_string();
        for (char c : s)
            if (!isdigit(c))
                throw "Invalid input";
        return stoi(s);
    }
    // static method to get float from the user with input validation
    static float get_float() {
        string s = get_string();
        bool point = false;
        for (char c : s)
            if (c == '.' && !point)
                point = true;
            else if (!isdigit(c))
                throw "Invalid input";
        return stof(s);
    }
    // static method to get string from the user
    static string get_string() {
        string s;
        getline(cin, s);
        if (s.empty())
            throw "Invalid input";
        return s;
    }

public:
    // static method to get choice from the user
    static int get_choice(string choices[], int n) {
        for (int i = 0; i < n; i++)
            cout << i + 1 << ". " << choices[i] << endl;
        int choice = get_int();
        if (choice < 1 || choice > n)
            throw "Invalid choice";
        return choice;
    }
};

// Frame class to represent a frame in the buffer
class Frame {
public:
    int id;
    int timestamp;

public:
    Frame() : id(-1), timestamp(-1) {}
    Frame(int id, int timestamp) : id(id), timestamp(timestamp) {}

    void display() {
        cout << "Frame(id=" << id << ", timestamp=" << timestamp << ")" << endl;
    }
};

class Node {
public:
    Frame data;
    Node* next;
    Node* prev;

public:
    Node(Frame& data) : data(data), prev(nullptr), next(nullptr) {}
};

class CircularLinkedList {
public:
    Node* tail;

public:
    CircularLinkedList() : tail(nullptr) {}

    // method to insert a frame at the tail of the list
    void insertAtTail(Frame& data) {
        Node* newNode = new Node(data);
        if (!tail) {
            tail = newNode;
            tail->next = tail;
            tail->prev = tail;
        }
        else {
            newNode->next = tail->next;
            newNode->prev = tail;
            tail->next->prev = newNode;
            tail->next = newNode;
            tail = newNode;
        }
    }
};

class Buffer {
public:
    CircularLinkedList frames;
    int totalTime;
    int timeIncrement;
    int numFrames;
    int frameSize;
    bool isPaused;
    Node* currentFrame;

public:
    // Constructor to initialize the buffer with the given details
    // - totalTime: total time of the buffer
    // - timeIncrement: time increment between frames
    // - frameSize: size of each frame
    // The frames will be created from 1 to totalTime with the given time increment
    Buffer(int totalTime, int timeIncrement, int frameSize) : totalTime(totalTime), timeIncrement(timeIncrement), frameSize(frameSize), isPaused(false), currentFrame(nullptr) {
        numFrames = (totalTime / timeIncrement) + 1;
        for (int i = 0; i < numFrames; i++) {
            Frame frame(i+1, i * timeIncrement);
            frames.insertAtTail(frame);
        }
        currentFrame = frames.tail->next;
    }

    // Methods to seek frames in the buffer

    // method to seek forward by n frames
    void seekForward(int nFrames) {
        for (int i = 0; i < nFrames; i++) {
            currentFrame = currentFrame->next;
            if (currentFrame == frames.tail)
				throw "End of buffer reached";
        }
    }

    // method to seek backward by n frames
    void seekBackward(int nFrames) {
        for (int i = 0; i < nFrames; i++) {
            currentFrame = currentFrame->prev;
            if (currentFrame == frames.tail->prev)
				throw "Start of buffer reached";
        }
    }

    void seekToStart() {
        currentFrame = frames.tail->next;
    }

    void seekToEnd() {
        currentFrame = frames.tail;
    }

    // Methods to check the state of the buffer

    bool isStopped() {
        return currentFrame == frames.tail;
    }

    bool isAtStart() {
        return currentFrame == frames.tail->next;
    }

    // Methods to control the playback

    void pause() {
        isPaused = true;
    }

    void resume() {
        isPaused = false;
    }

    void stop() {
        currentFrame = frames.tail;
    }

    // Methods to display output

    // method to display the current frame
    void displayCurrentFrame() {
        currentFrame->data.display();
        if (isPaused)
            throw "Playback is paused";
    }

    // method to play frames from the current frame
    void playFromHere() {
        if (isPaused)
            throw "Playback is paused";
        if (isStopped())
            throw "Playback is stopped";
        do {
			displayCurrentFrame();
            currentFrame = currentFrame->next;
        } while (currentFrame != frames.tail->next);
    }

    // method to play frames from the start
    void playFromStart() {
        currentFrame = frames.tail->next;
        playFromHere();
    }

    // method to display all frames in the buffer
    void displayFrames() {
        if (!frames.tail)
            throw "Buffer is empty";
        Node* temp = frames.tail->next;
        do {
            temp->data.display();
            temp = temp->next;
        } while (temp != frames.tail->next);
    }

    // static method to get buffer details from the user
    static Buffer getBufferFromUser() {
        cout << "Enter total time: ";
        int totalTime = Utility::get_int();
        cout << "Enter time increment: ";
        int timeIncrement = Utility::get_int();
		if (timeIncrement <= 0)
			throw "Time increment should be greater than 0";
		if (timeIncrement > totalTime)
			throw "Time increment should be less than or equal to total time";
        cout << "Enter frame size: ";
        int frameSize = Utility::get_int();
        return Buffer(totalTime, timeIncrement, frameSize);
    }
};

int main() {
    try {
        // Getting buffer details from the user using static method
        cout << "Enter buffer details:" << endl;
        Buffer b = Buffer::getBufferFromUser();
        string choices[] = {
            "Seek Forward by n frames",
            "Seek Backward by n frames",
			"Seek to the start",
			"Seek to the end",
            "Play from here",
            "Play from start",
            "Play next frame",
            "Play previous frame",
            "Pause",
            "Resume",
            "Stop",
            "Display frames",
            "Exit",
        };
        while (true) {
            system("cls");
            try {
                try {
                    // Displaying the current frame
                    // If the playback is paused, it will throw an exception
                    cout << "Current frame: ";
                    b.displayCurrentFrame();
                }
                catch (const char* e) {
                    cout << e << endl;
                }
                cout << endl;
                
                // Displaying the menu and getting the user choice
                int choice = Utility::get_choice(choices, 13);
                system("cls");

                cout << choices[choice - 1] << endl;

                switch (choice) {
                case 1:
                    cout << "Enter number of frames to seek forward: ";
                    b.seekForward(Utility::get_int());
                    cout << "Seeked forward" << endl;
                    break;
                case 2:
                    cout << "Enter number of frames to seek backward: ";
                    b.seekBackward(Utility::get_int());
                    cout << "Seeked backward" << endl;
                    break;
				case 3:
					b.seekToStart();
					cout << "Seeked to start" << endl;
					break;
				case 4:
					b.seekToEnd();
					cout << "Seeked to end" << endl;
					break;
                case 5:
                    b.playFromHere();
                    break;
                case 6:
                    b.playFromStart();
                    break;
                case 7:
                    b.seekForward(1);
                    cout << "Played next frame" << endl;
                    break;
                case 8:
                    b.seekBackward(1);
                    cout << "Played previous frame" << endl;
                    break;
                case 9:
                    b.pause();
                    cout << "Playback paused" << endl;
                    break;
                case 10:
                    b.resume();
                    cout << "Playback resumed" << endl;
                    break;
                case 11:
                    b.stop();
                    cout << "Playback stopped" << endl;
                    break;
                case 12:
                    b.displayFrames();
                    break;
                case 13:
                    return 0;
                }
            }
            catch (const char* e) {
                cout << e << endl;
            }
            system("pause");
        }
    }
    catch (const char* e) {
        cout << e << endl;
    }
    return 0;
}
