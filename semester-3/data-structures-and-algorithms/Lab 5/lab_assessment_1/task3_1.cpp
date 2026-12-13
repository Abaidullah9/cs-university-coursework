#include <iostream>
#include <string>

using namespace std;

class node {
public:
    node* nxt;
    node* prev;
    string name;
    string artist;
    int time;

    node(string name, string artist, int time) : name(name), artist(artist), time(time), nxt(nullptr), prev(nullptr) {}//constructor
};

class list {
    node* head;
    node* current;
    int max;
    int size;
public:
    list() : head(nullptr), current(nullptr), max(10), size(0) {}

    bool unique(string n, string a) {
        node* temp = head;
        while (temp != nullptr) {
            if (temp->name == n && temp->artist == a) {
                return false; // Return false ....if .
            }
            temp = temp->nxt;
        }
        return true;
    }

    void addsong(node* newnode) {
        if (!unique(newnode->name, newnode->artist)) {
            cout << "Enter unique names\n";
            return;
        }
        if (size >= max) {
            cout << "Playlist is full. Cannot add more songs.\n";
            return;
        }
        if (size == 0) {
            head = newnode;
            head->nxt = nullptr;
        }
        else {
            newnode->nxt = head;
            head->prev = newnode;
            head = newnode;
        }
        size++;
        cout << "Added song: " << newnode->name << " to the playlist.\n";
    }

    void remove(string post) {
        if (head == nullptr) {
            cout << "List is already empty\n";//if size of list is  0
            return;
        }

        if (head->name == post) {
            node* temp = head;
            head = head->nxt;
            if (head != nullptr) head->prev = nullptr;
            delete temp;
            size--;//size decrement
            cout << "Removed song: " << post << " from the playlist.\n";
            return;
        }

        node* temp = head;
        while (temp != nullptr && temp->name != post) {
            temp = temp->nxt;
        }

        if (temp != nullptr) {
            if (temp->prev != nullptr) temp->prev->nxt = temp->nxt;
            if (temp->nxt != nullptr) temp->nxt->prev = temp->prev;
            delete temp;
            size--;
            cout << "Removed song: " << post << " from the playlist.\n";
        }
        else {
            cout << "\nNo Match Found\n";
        }
    }

    void moveUp() {//navigating
        if (size == 0) {
            cout << "Playlist is empty. Cannot play songs.\n";
            return;
        }
        if (current == nullptr) {
            current = head;
        }
        else {
            current = current->nxt;
        }
        if (current != nullptr) {
            cout << "The current song is: " << current->name << endl;
        }
        else {
            cout << "Reached the end of the playlist.\n";
        }
    }

    void moveDown() {//navigatinf down
        if (size == 0) {
            cout << "Playlist is empty. Cannot play songs.\n";
            return;
        }
        if (current == nullptr) {
            current = head;
        }
        else {
            current = current->prev;
        }
        if (current != nullptr) {
            cout << "The current song is: " << current->name << endl;
        }
        else {
            cout << "At the start of the playlist.\n";
        }
    }

    void display() {//function to diaplay
        if (head == nullptr) {
            cout << "The playlist is empty.\n";
            return;
        }
        node* temp = head;
        cout << "The song library:\n";
        while (temp != nullptr) {
            cout << temp->name << " - " << temp->artist << " - " << temp->time << " seconds\n";
            temp = temp->nxt;
        }
        cout << endl;
    }

    bool seeksong(string nam) {//to search song
        if (size == 0) {
            cout << "Empty List !!\n";
            return false;
        }
        node* temp = head;
        while (temp != nullptr) {
            if (temp->name == nam) {
                cout << "Found song: " << temp->name << " by " << temp->artist << ". Duration: " << temp->time << " seconds.\n";
                return true;
            }
            temp = temp->nxt;
        }
        cout << "Song not found in the playlist.\n";
        return false;
    }

    void clear() {//function to clear list
        while (head != nullptr) {
            remove(head->name);
        }
        cout << "Playlist cleared.\n";
    }

    void showCurrentSong() {//function to see the the playing song
        if (current != nullptr) {
            cout << "Currently playing: " << current->name << " by " << current->artist << " - " << current->time << " seconds.\n";
        }
        else {
            cout << "No song is currently playing.\n";
        }
    }

    int getSize() const { return size; }
};

// Fixed number of playlists, max 5
list playlists[5];
string playlistNames[5];
int playlistCount = 0;

void displayPlaylist(string playlistName) {
    for (int i = 0; i < playlistCount; i++) {
        if (playlistNames[i] == playlistName) {
            playlists[i].display();
            return;
        }
    }
    cout << "Playlist '" << playlistName << "' does not exist.\n";
}

void addSongToPlaylist(string playlistName, node* newSong) {
    for (int i = 0; i < playlistCount; i++) {
        if (playlistNames[i] == playlistName) {
            playlists[i].addsong(newSong);
            return;
        }
    }
    cout << "Playlist '" << playlistName << "' does not exist.\n";
}

void removePlaylist(string playlistName) {
    for (int i = 0; i < playlistCount; i++) {
        if (playlistNames[i] == playlistName) {
            playlists[i].clear();
            for (int j = i; j < playlistCount - 1; j++) {
                playlistNames[j] = playlistNames[j + 1];
                playlists[j] = playlists[j + 1];
            }
            playlistCount--;
            cout << "Removed playlist: '" << playlistName << "'.\n";
            return;
        }
    }
    cout << "Playlist '" << playlistName << "' does not exist.\n";
}

void menu() {
    cout << "\n--- Playlist Manager Menu ---\n";
    cout << "1. Add Playlist\n";
    cout << "2. Add Song to Playlist\n";
    cout << "3. Display Playlist\n";
    cout << "4. Search for Song\n";
    cout << "5. Move Up in Playlist\n";
    cout << "6. Move Down in Playlist\n";
    cout << "7. Show Currently Playing Song\n";
    cout << "8. Remove Song from Playlist\n";
    cout << "9. Remove Playlist\n";
    cout << "10. Exit\n";
}

int main() {
    int choice;
    string playlistName;

    while (true) {
        menu();
        cout << "Enter your choice: ";
        cin >> choice;

        switch (choice) {
        case 1: // Add Playlist
            if (playlistCount >= 5) {
                cout << "Maximum number of playlists reached.\n";
                break;
            }
            cout << "Enter playlist name: ";
            cin >> playlistName;
            playlistNames[playlistCount] = playlistName;
            playlistCount++;
            cout << "Playlist '" << playlistName << "' added.\n";
            break;

        case 2: { // Add Song to Playlist
            cout << "Enter playlist name: ";
            cin >> playlistName;
            string songName, artistName;
            int duration;

            cout << "Enter song name: ";
            cin >> songName; // Take song name input
            cout << "Enter artist name: ";
            cin >> artistName; // Take artist name input
            cout << "Enter duration in seconds: ";
            cin >> duration; // Take duration input

            addSongToPlaylist(playlistName, new node(songName, artistName, duration)); // Add user-defined song to the playlist
            break;
        }

        case 3: // Display Playlist
            cout << "Enter playlist name: ";
            cin >> playlistName;
            displayPlaylist(playlistName);
            break;

        case 4: { // Search for Song
            cout << "Enter playlist name: ";
            cin >> playlistName;
            string searchSong;
            cout << "Enter the name of the song you want to search: ";
            cin >> searchSong;
            for (int i = 0; i < playlistCount; i++) {
                if (playlistNames[i] == playlistName) {
                    playlists[i].seeksong(searchSong);
                    break;
                }
            }
            break;
        }

        case 5: // Move Up in Playlist
            cout << "Enter playlist name: ";
            cin >> playlistName;
            for (int i = 0; i < playlistCount; i++) {
                if (playlistNames[i] == playlistName) {
                    playlists[i].moveUp();
                    break;
                }
            }
            break;

        case 6: // Move Down in Playlist
            cout << "Enter playlist name: ";
            cin >> playlistName;
            for (int i = 0; i < playlistCount; i++) {
                if (playlistNames[i] == playlistName) {
                    playlists[i].moveDown();
                    break;
                }
            }
            break;

        case 7: // Show Currently Playing Song
            cout << "Enter playlist name: ";
            cin >> playlistName;
            for (int i = 0; i < playlistCount; i++) {
                if (playlistNames[i] == playlistName) {
                    playlists[i].showCurrentSong();
                    break;
                }
            }
            break;

        case 8: { // Remove Song from Playlist
            cout << "Enter playlist name: ";
            cin >> playlistName;
            string songName;
            cout << "Enter the name of the song you want to remove: ";
            cin >> songName;
            for (int i = 0; i < playlistCount; i++) {
                if (playlistNames[i] == playlistName) {
                    playlists[i].remove(songName);
                    break;
                }
            }
            break;
        }

        case 9: // Remove Playlist
            cout << "Enter playlist name: ";
            cin >> playlistName;
            removePlaylist(playlistName);
            break;

        case 10: // Exit
            cout << "Exiting...\n";
            return 0;

        default:
            cout << "Invalid choice. Please try again.\n";
        }
    }

    return 0;
}