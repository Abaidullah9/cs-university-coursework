#include <iostream>
#include <string>

using namespace std;

class Song
{
public:
    string title;
    string artist;
    int duration; 

    Song(string t, string a, int d) : title(t), artist(a), duration(d) {}
};

// Node class representing a doubly linked list node
class Node
{
public:
    Song song;
    Node *next;
    Node *prev;

    Node(Song s) : song(s), next(nullptr), prev(nullptr) {}
};

// Playlist class managing a single playlist
class Playlist
{
private:
    Node *head;
    Node *tail;
    Node *currentlyPlaying;
    int songCount;
    static const int maxSongs = 100;

public:
    string playlistName;

    Playlist(string name) : playlistName(name), head(nullptr), tail(nullptr), currentlyPlaying(nullptr), songCount(0) {}

    // Add a song to the playlist
    void addSong(string title, string artist, int duration)
    {
        // Check for duplicate song
        if (findSong(title))
        {
            cout << "Error: Song already exists in the playlist.\n";
            return;
        }

        // Check if max limit is reached
        if (songCount >= maxSongs)
        {
            cout << "Error: Playlist is full (max " << maxSongs << " songs).\n";
            return;
        }

        Song newSong(title, artist, duration);
        Node *newNode = new Node(newSong);

        if (!head)
        {
            // First song in the playlist
            head = tail = newNode;
        }
        else
        {
            // Add to the end of the playlist
            tail->next = newNode;
            newNode->prev = tail;
            tail = newNode;
        }

        // Set currently playing to the first song if this is the first addition
        if (!currentlyPlaying)
        {
            currentlyPlaying = head;
        }

        songCount++;
        cout << "Song '" << title << "' added to playlist '" << playlistName << "'.\n";
    }

    // Remove a song from the playlist
    void removeSong(string title)
    {
        Node *toDelete = findSong(title);
        if (!toDelete)
        {
            cout << "Error: Song not found in the playlist.\n";
            return;
        }

        if (toDelete == head)
        {
            head = head->next;
            if (head)
                head->prev = nullptr;
        }
        else if (toDelete == tail)
        {
            tail = tail->prev;
            if (tail)
                tail->next = nullptr;
        }
        else
        {
            toDelete->prev->next = toDelete->next;
            toDelete->next->prev = toDelete->prev;
        }

        if (toDelete == currentlyPlaying)
        {
            currentlyPlaying = head;
        }

        delete toDelete;
        songCount--;
        cout << "Song removed from playlist.\n";
    }

    // Display playlist songs
    void displaySongs()
    {
        if (!head)
        {
            cout << "Playlist is empty.\n";
            return;
        }

        Node *temp = head;
        cout << "Songs in playlist '" << playlistName << "':\n";
        while (temp)
        {
            cout << "- " << temp->song.title << " by " << temp->song.artist << " (" << temp->song.duration << " seconds)\n";
            temp = temp->next;
        }
    }

    // Move song up in the playlist
    void moveUp(string title)
    {
        Node *toMove = findSong(title);
        if (!toMove || toMove == head)
        {
            cout << "Cannot move song up.\n";
            return;
        }

        Node *prevNode = toMove->prev;

        // Swap toMove with the previous node
        if (prevNode->prev)
            prevNode->prev->next = toMove;
        if (toMove->next)
            toMove->next->prev = prevNode;

        toMove->prev = prevNode->prev;
        prevNode->next = toMove->next;
        toMove->next = prevNode;
        prevNode->prev = toMove;

        if (prevNode == head)
            head = toMove;
        if (toMove == tail)
            tail = prevNode;

        cout << "Song moved up in the playlist.\n";
    }

    // Move song down in the playlist
    void moveDown(string title)
    {
        Node *toMove = findSong(title);
        if (!toMove || toMove == tail)
        {
            cout << "Cannot move song down.\n";
            return;
        }

        Node *nextNode = toMove->next;

        // Swap toMove with the next node
        if (toMove->prev)
            toMove->prev->next = nextNode;
        if (nextNode->next)
            nextNode->next->prev = toMove;

        nextNode->prev = toMove->prev;
        toMove->next = nextNode->next;
        toMove->prev = nextNode;
        nextNode->next = toMove;

        if (toMove == head)
            head = nextNode;
        if (nextNode == tail)
            tail = toMove;

        cout << "Song moved down in the playlist.\n";
    }

    // Seek a specific song by title
    void seekSong(string title)
    {
        Node *found = findSong(title);
        if (!found)
        {
            cout << "Song not found in the playlist.\n";
            return;
        }

        currentlyPlaying = found;
        cout << "Currently playing '" << currentlyPlaying->song.title << "' by " << currentlyPlaying->song.artist << ".\n";
    }

    // Get the currently playing song
    void getCurrentSong()
    {
        if (!currentlyPlaying)
        {
            cout << "No song is currently playing.\n";
            return;
        }

        cout << "Currently playing: '" << currentlyPlaying->song.title << "' by " << currentlyPlaying->song.artist << ".\n";
    }

private:
    // Helper function to find a song by title
    Node *findSong(string title)
    {
        Node *temp = head;
        while (temp)
        {
            if (temp->song.title == title)
            {
                return temp;
            }
            temp = temp->next;
        }
        return nullptr;
    }
};

// Function to display all playlists
void displayAllPlaylists(Playlist *playlists[], int count)
{
    if (count == 0)
    {
        cout << "No playlists available.\n";
        return;
    }
    cout << "Playlists:\n";
    for (int i = 0; i < count; i++)
    {
        cout << "- " << playlists[i]->playlistName << "\n";
    }
}

// Function to display the main menu
void displayMenu()
{
    cout << "\n--- Music Playlist Management System ---\n";
    cout << "1. Create Playlist\n";
    cout << "2. Add Song to Playlist\n";
    cout << "3. Remove Song from Playlist\n";
    cout << "4. Display Playlist Songs\n";
    cout << "5. Move Song Up\n";
    cout << "6. Move Song Down\n";
    cout << "7. Seek to Song\n";
    cout << "8. Get Current Song\n";
    cout << "9. Display All Playlists\n"; // New option added
    cout << "10. Exit\n";                 // Updated exit option
    cout << "Choose an option: ";
}

int main()
{
    Playlist *playlists[10]; // Array to hold up to 10 playlists
    int playlistCount = 0;   // Count of playlists

    while (true)
    {
        displayMenu();
        int choice;
        cin >> choice;

        if (choice == 10)
        { // Updated exit option
            cout << "Exiting the program.\n";
            break; // Exit the program
        }

        string playlistName, songTitle, artistName;
        int duration;

        switch (choice)
        {
        case 1: // Create Playlist
            if (playlistCount >= 10)
            {
                cout << "Maximum number of playlists reached.\n";
                break;
            }
            
            cout << "Enter playlist name: ";
            cin.ignore(); // Clear the newline character from the input buffer
            getline(cin, playlistName);

            // Check if a playlist with the same name already exists
            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    cout << "Error: A playlist with the name '" << playlistName << "' already exists.\n";
                    break;
                }
            }

            // If no duplicate found, create the new playlist
            playlists[playlistCount++] = new Playlist(playlistName);
            cout << "Playlist '" << playlistName << "' created successfully.\n";
            break;

        case 2: // Add Song to Playlist
            cout << "Enter playlist name: ";
            cin.ignore();
            getline(cin, playlistName);
            cout << "Enter song title: ";
            getline(cin, songTitle);
            cout << "Enter artist name: ";
            getline(cin, artistName);
            cout << "Enter song duration (in seconds): ";
            cin >> duration;

            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    playlists[i]->addSong(songTitle, artistName, duration);
                    break;
                }
            }
            break;

        case 3: // Remove Song from Playlist
            cout << "Enter playlist name: ";
            cin.ignore();
            getline(cin, playlistName);
            cout << "Enter song title to remove: ";
            getline(cin, songTitle);

            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    playlists[i]->removeSong(songTitle);
                    break;
                }
            }
            break;

        case 4: // Display Playlist Songs
            cout << "Enter playlist name: ";
            cin.ignore();
            getline(cin, playlistName);

            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    playlists[i]->displaySongs();
                    break;
                }
            }
            break;

        case 5: // Move Song Up
            cout << "Enter playlist name: ";
            cin.ignore();
            getline(cin, playlistName);
            cout << "Enter song title to move up: ";
            getline(cin, songTitle);

            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    playlists[i]->moveUp(songTitle);
                    break;
                }
            }
            break;

        case 6: // Move Song Down
            cout << "Enter playlist name: ";
            cin.ignore();
            getline(cin, playlistName);
            cout << "Enter song title to move down: ";
            getline(cin, songTitle);

            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    playlists[i]->moveDown(songTitle);
                    break;
                }
            }
            break;

        case 7: // Seek to Song
            cout << "Enter playlist name: ";
            cin.ignore();
            getline(cin, playlistName);
            cout << "Enter song title to seek: ";
            getline(cin, songTitle);

            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    playlists[i]->seekSong(songTitle);
                    break;
                }
            }
            break;

        case 8: // Get Current Song
            cout << "Enter playlist name: ";
            cin.ignore();
            getline(cin, playlistName);

            for (int i = 0; i < playlistCount; i++)
            {
                if (playlists[i]->playlistName == playlistName)
                {
                    playlists[i]->getCurrentSong();
                    break;
                }
            }
            break;

        case 9: // Display All Playlists
            displayAllPlaylists(playlists, playlistCount);
            break;

        default:
            cout << "Invalid option. Please try again.\n";
            break;
        }
    }

    // Clean up dynamically allocated memory
    for (int i = 0; i < playlistCount; i++)
    {
        delete playlists[i];
    }

    return 0;
}
