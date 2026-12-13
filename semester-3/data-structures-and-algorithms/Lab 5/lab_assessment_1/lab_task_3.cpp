#include <iostream>
#include <string>

using namespace std;

class Song
{
public:
    string songTitle;
    string artist;
    int duration;
    Song(string title, string artistName, int durationInSeconds)
        : songTitle(title), artist(artistName), duration(durationInSeconds) {}
};

class Node
{
public:
    Song data;
    Node *next;
    Node *prev;

    Node(Song song) : data(song), next(nullptr), prev(nullptr) {}
};

class Playlist
{
private:
    Node *head;
    Node *prevptr;
    Node *currentlyPlaying;
    int count_song;
    const int maxSongs = 100;

public:
    Playlist() : head(nullptr), prevptr(nullptr), currentlyPlaying(nullptr), count_song(0) {}

    void addSong(string title, string artist, int duration)
    {
        if (count_song >= maxSongs)
        {
            cout << "Error: Playlist is full!" << endl;
            return;
        }
        if (isDuplicate(title, artist))
        {
            cout << "Error: Song already exists in the playlist!" << endl;
            return;
        }

        Song newSong(title, artist, duration);
        Node *new_Node = new Node(newSong);

        if (!head)
        {
            head = prevptr = new_Node;
        }
        else
        {
            prevptr->next = new_Node;
            new_Node->prev = prevptr;
            prevptr = new_Node;
        }

        if (!currentlyPlaying)
        {
            currentlyPlaying = head;
        }

        count_song++;
    }

    void removeSong(string title)
    {
        Node *currentptr = head;

        while (currentptr)
        {
            if (currentptr->data.songTitle == title)
            {
                if (currentptr == currentlyPlaying)
                {
                    if (currentptr->next)
                    {
                        currentlyPlaying = currentptr->next;
                    }
                    else if (currentptr->prev)
                    {
                        currentlyPlaying = currentptr->prev;
                    }
                    else
                    {
                        currentlyPlaying = nullptr; // Handle case where there's no next or prev node
                    }
                }

                if (currentptr->prev)
                    currentptr->prev->next = currentptr->next;
                if (currentptr->next)
                    currentptr->next->prev = currentptr->prev;
                if (currentptr == head)//currentptr == headptr: If the song being removed is the first node in the list (i.e., it's the head), the head pointer (headptr) is updated to point to the next node (currentptr->next).
                    head = currentptr->next;
                if (currentptr == prevptr)//currentptr == prevptr: If the song being removed is the last node in the list (i.e., it's the tail), the tail pointer (prevptr) is updated to point to the previous node (currentptr->prev).
                    prevptr = currentptr->prev;

                delete currentptr;
                count_song--;
                return;
            }
            currentptr = currentptr->next;
        }
        cout << "Error: Song not found!" << endl;
    }

    void moveUp(string title)
    {
        Node *currentptr = head;

        while (currentptr)
        {
            if (currentptr->data.songTitle == title && currentptr->prev)
            {
                Node *prevNode = currentptr->prev;

                // Swap nodes
                if (prevNode->prev)
                    prevNode->prev->next = currentptr;
                if (currentptr->next)
                    currentptr->next->prev = prevNode;

                currentptr->prev = prevNode->prev;
                prevNode->next = currentptr->next;

                currentptr->next = prevNode;
                prevNode->prev = currentptr;

                if (prevNode == head)
                    head = currentptr;
                if (currentptr == prevptr)
                    prevptr = prevNode;

                return;
            }
            currentptr = currentptr->next;
        }
        cout << "Error: Song not found or already at the top!" << endl;
    }

    void moveDown(string title)
    {
        Node *currentptr = head;

        while (currentptr)
        {
            if (currentptr->data.songTitle == title && currentptr->next)
            {
                Node *nextNode = currentptr->next;

                // Swap nodes
                if (nextNode->next)
                    nextNode->next->prev = currentptr;
                if (currentptr->prev)
                    currentptr->prev->next = nextNode;

                currentptr->next = nextNode->next;
                nextNode->prev = currentptr->prev;

                currentptr->prev = nextNode;
                nextNode->next = currentptr;

                if (currentptr == head)
                    head = nextNode;
                if (nextNode == prevptr)
                    prevptr = currentptr;

                return;
            }
            currentptr = currentptr->next;
        }
        cout << "Error: Song not found or already at the bottom!" << endl;
    }

    void seekSong(string title)
    {
        Node *currentptr = head;
        int position = 1;

        while (currentptr)
        {
            if (currentptr->data.songTitle == title)
            {
                cout << "Song '" << title << "' found at position " << position << "." << endl;
                currentlyPlaying = currentptr;
                return;
            }
            currentptr = currentptr->next;
            position++;
        }
        cout << "Error: Song not found!" << endl;
    }

    void getCurrentSong()
    {
        if (!currentlyPlaying)
        {
            cout << "No song is currently playing." << endl;
            return;
        }
        cout << "Currently Playing: '" << currentlyPlaying->data.songTitle
             << "' by " << currentlyPlaying->data.artist << endl;
    }

    void displayPlaylist()
    {
        if (!head)
        {
            cout << "Playlist is empty!" << endl;
            return;
        }

        Node *currentptr = head;
        cout << "Playlist:" << endl;

        while (currentptr)
        {
            cout << "- " << currentptr->data.songTitle << " by " << currentptr->data.artist << endl;
            currentptr = currentptr->next;
        }
    }

    bool isDuplicate(string title, string artist)
    {
        Node *currentptr = head;

        while (currentptr)
        {
            if (currentptr->data.songTitle == title && currentptr->data.artist == artist)
            {
                return true;
            }
            currentptr = currentptr->next;
        }
        return false;
    }
};

void showMenu()
{
    cout << "\n--- Playlist Menu ---\n";
    cout << "1. Add Song\n";
    cout << "2. Remove Song\n";
    cout << "3. Move Song Up\n";
    cout << "4. Move Song Down\n";
    cout << "5. Seek Song\n";
    cout << "6. Get Current Song\n";
    cout << "7. Display Playlist\n";
    cout << "8. Exit\n";
    cout << "Enter your choice: ";
}

int main()
{
    Playlist playlist;
    int choice;
    string title, artist;
    int duration;

    while (true)
    {
        showMenu();
        cin >> choice;

        switch (choice)
        {
        case 1:
            cout << "Enter song title: ";
            cin.ignore();
            getline(cin, title);
            cout << "Enter artist name: ";
            getline(cin, artist);
            cout << "Enter song duration (in seconds): ";
            cin >> duration;
            playlist.addSong(title, artist, duration);
            cout << "Song '" << title << "' added to the playlist." << endl;

            break;

        case 2:
            cout << "Enter song title to remove: ";
            cin.ignore();
            getline(cin, title);
            playlist.removeSong(title);
            cout << "Song '" << title << "' removed from the playlist." << endl;
            break;

        case 3:
            cout << "Enter song title to move up: ";
            cin.ignore();
            getline(cin, title);
            playlist.moveUp(title);
            cout << "Moved '" << title << "' up in the playlist." << endl;

            break;

        case 4:
            cout << "Enter song title to move down: ";
            cin.ignore();
            getline(cin, title);
            playlist.moveDown(title);
            cout << "Moved '" << title << "' down in the playlist." << endl;

            break;

        case 5:
            cout << "Enter song title to seek: ";
            cin.ignore();
            getline(cin, title);
            playlist.seekSong(title);
            break;

        case 6:
            playlist.getCurrentSong();
            break;

        case 7:
            playlist.displayPlaylist();
            break;

        case 8:
            cout << "Exiting the program." << endl;
            return 0;

        default:
            cout << "Invalid choice! Please try again." << endl;
        }
    }
}
