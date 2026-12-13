#include <fstream>
#include <iostream>
#include <sstream>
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
    // static method to get int from the user with input validation
    static int get_float() {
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

// Node class to represent a node in the linked list
// The node uses template to store any type of data
// It is needed to store the instances of the Song class and Playlist class
template <class T>
class Node {
public:
    T* data;
    Node* next;
    Node* prev;

public:
    Node(T* data) : data(data), next(nullptr), prev(nullptr) {}
};

// Template class to represent a doubly linked list of any type of data
// It is needed to store the Node instances of the Song class and Playlist class
template <class T>
class DoublyLinkedList {
public:
    Node<T>* head;
    Node<T>* tail;

public:
    DoublyLinkedList() : head(nullptr), tail(nullptr) {}

    // Methods to add and remove nodes from the list

    void addToTail(T* item) {
        Node<T>* newNode = new Node<T>(item);
        if (!head)
            head = tail = newNode;
        else {
            tail->next = newNode;
            newNode->prev = tail;
            tail = newNode;
        }
    }

    void addToHead(T* item) {
        Node<T>* newNode = new Node<T>(item);
        if (!head)
            head = tail = newNode;
        else {
            head->prev = newNode;
            newNode->next = head;
            head = newNode;
        }
    }

    void removeFromHead() {
        if (!head)
            throw "List is empty";
        Node<T>* temp = head;
        head = head->next;
        if (head)
            head->prev = nullptr;
        else
            tail = nullptr;
        delete temp;
    }

    void removeFromTail() {
        if (!head)
            throw "List is empty";
        Node<T>* temp = tail;
        tail = tail->prev;
        if (tail)
            tail->next = nullptr;
        else
            head = nullptr;
        delete temp;
    }

    void remove(Node<T>* node) {
        if (node == head)
            removeFromHead();
        else if (node == tail)
            removeFromTail();
        else {
            node->prev->next = node->next;
            node->next->prev = node->prev;
            delete node;
        }
    }

    // method to swap two nodes in the list
    void Swap(Node<T>* a, Node<T>* b) {
        T* temp = a->data;
        a->data = b->data;
        b->data = temp;
    }

    // method to display all nodes in the list
    void display() {
        if (!head)
            throw "List is empty";
        Node<T>* temp = head;
        while (temp) {
            temp->data->display();
            temp = temp->next;
        }
    }

    // method to search for a node by title
    Node<T>* searchByTitle(string name) {
        Node<T>* temp = head;
        while (temp) {
            if (temp->data->title == name)
                return temp;
            temp = temp->next;
        }
        return nullptr;
    }
};

// Song class to represent a song with title, artist, and duration
class Song {
public:
    string title;
    string artist;
    int duration;

public:
    Song() : title(""), artist(""), duration(0) {}
    Song(string title, string artist, int duration) : title(title), artist(artist), duration(duration) {}

    void display() {
        cout << "Song(title=\"" << title << "\", artist=\"" << artist << "\", duration=" << duration << ")" << endl;
    }

    // overloaded operator to read the song from a file
    friend stringstream& operator>>(stringstream& ss, Song& song) {
        getline(ss, song.title, ',');
        getline(ss, song.artist, ',');
        ss >> song.duration;
        return ss;
    }

    // overloaded operator to write the song to a file
    friend ofstream& operator<<(ofstream& out, Song& song) {
        out << song.title << "," << song.artist << "," << song.duration << endl;
        return out;
    }
};

// Playlist class to represent a playlist with title and a list of songs
class Playlist {
public:
    string title;
    DoublyLinkedList<Song> songs;

public:
    Playlist() : title("") {}
    Playlist(string title) : title(title) {}

    void display() {
        cout << "Playlist(title=\"" << title << "\")" << endl;
    }
};

class StreamingService {
public:
    Node<Playlist>* currentPlaylist;
    Node<Song>* currentSong;

public:
    // constructor to load songs from a file
    StreamingService() : currentPlaylist(nullptr), currentSong(nullptr) {
        loadSongsFromFile("songs.csv");
    }

    // destructor to save songs to a file
    ~StreamingService() {
        saveSongsToFile("songs.csv");
    }

    // method to load songs from a file
    void loadSongsFromFile(string filename) {
        ifstream file(filename);
        if (!file.is_open())
            throw "File not found";

        string line;
        while (getline(file, line)) {
            stringstream ss(line);
            Song* song = new Song();
            ss >> *song;
            _allSongs.addToTail(song);
        }
        file.close();
    }

    // method to save songs to a file
    void saveSongsToFile(string filename) {
        ofstream file(filename);
        if (!file.is_open())
            throw "File not found";
        Node<Song>* temp = _allSongs.head;
        while (temp) {
            file << *temp->data;
            temp = temp->next;
        }
        file.close();
    }

    // Methods to create, delete, and select playlists
    
    void createPlaylist(string title) {
        if (_playlists.searchByTitle(title))
            throw "Playlist already exists";
        _playlists.addToTail(new Playlist(title));
    }

    void deletePlaylist(string title) {
        Node<Playlist>* playlistNode = _playlists.searchByTitle(title);
        if (!playlistNode) {
            throw "Playlist not found";
        }
        if (currentPlaylist == playlistNode)
            currentPlaylist = nullptr;
        _playlists.remove(playlistNode);
    }

    void selectPlaylist(string title) {
        Node<Playlist>* playlistNode = _playlists.searchByTitle(title);
        if (!playlistNode)
            throw "Playlist not found";
        currentPlaylist = playlistNode;
    }

    void previousPlaylist() {
        if (!currentPlaylist->prev)
            throw "No previous playlist";
        currentPlaylist = currentPlaylist->prev;
    }

    void nextPlaylist() {
        if (!currentPlaylist->next)
            throw "No next playlist";
        currentPlaylist = currentPlaylist->next;
    }

    // Methods to add and remove songs from the current playlist

    void addSongToCurrentPlaylist(string title) {
        if (!currentPlaylist)
            throw "No playlist selected";
        Node<Song>* songNode = _allSongs.searchByTitle(title);
        if (!songNode)
            throw "Song not found";
        if (currentPlaylist->data->songs.searchByTitle(title))
            throw "Song already exists in playlist";
        currentPlaylist->data->songs.addToTail(songNode->data);
    }

    void removeSongFromCurrentPlaylist(string title) {
        if (!currentPlaylist)
            throw "No playlist selected";
        Node<Song>* songNode = currentPlaylist->data->songs.searchByTitle(title);
        if (!songNode)
            throw "Song not found";
        if (currentSong == songNode)
            currentSong = nullptr;
        currentPlaylist->data->songs.remove(songNode);
    }

    // Methods to move the song up and down in the current playlist

    void moveSongUpInCurrentPlaylist(string title) {
        if (!currentPlaylist)
            throw "No playlist selected";
        Node<Song>* songNode = currentPlaylist->data->songs.searchByTitle(title);
        if (!songNode)
            throw "Song not found";
        if (songNode == currentPlaylist->data->songs.head)
            throw "Song is already at the top";
        currentPlaylist->data->songs.Swap(songNode, songNode->prev);
    }

    void moveSongDownInCurrentPlaylist(string title) {
        if (!currentPlaylist)
            throw "No playlist selected";
        Node<Song>* songNode = currentPlaylist->data->songs.searchByTitle(title);
        if (!songNode)
            throw "Song not found";
        if (songNode == currentPlaylist->data->songs.tail)
            throw "Song is already at the bottom";
        currentPlaylist->data->songs.Swap(songNode, songNode->next);
    }

    void playSongFromCurrentPlaylist(string title) {
        if (!currentPlaylist)
            throw "No playlist selected";
        currentSong = currentPlaylist->data->songs.searchByTitle(title);
    }

    void nextSong() {
        if (!currentSong->next)
            throw "No next song";
        currentSong = currentSong->next;
    }

    void previousSong() {
        if (!currentSong->prev)
            throw "No previous song";
        currentSong = currentSong->prev;
    }

    // method to display the current playlist and song
    // - it displays the current playlist, next playlist, and previous playlist
    // = it also displays the current song, next song, and previous song
    void displayPlayer() {
        if (!currentPlaylist)
            return;
        cout << "Current Playlist: ";
        currentPlaylist->data->display();
        if (currentPlaylist->next) {
            cout << "Next Playlist: ";
            currentPlaylist->next->data->display();
        }
        if (currentPlaylist->prev) {
            cout << "Previous Playlist: ";
            currentPlaylist->prev->data->display();
        }
        cout << endl;
        if (!currentSong)
            return;
        cout << "Current Song: ";
        currentSong->data->display();
        if (currentSong->next) {
            cout << "Next Song: ";
            currentSong->next->data->display();
        }
        if (currentSong->prev) {
            cout << "Previous Song: ";
            currentSong->prev->data->display();
        }
        cout << endl;
    }

    void displayPlayLists() {
        _playlists.display();
    }

    void displaySongs() {
        _allSongs.display();
    }

    void displaySongsInCurrentPlaylist() {
        if (!currentPlaylist)
            throw "No playlist selected";
        currentPlaylist->data->songs.display();
    }

private:
    DoublyLinkedList<Playlist> _playlists;
    DoublyLinkedList<Song> _allSongs;
};

int main() {
    try {
        StreamingService ss;
        string choices[] = {
            "Display playlists",
            "Create playlist",
            "Delete playlist",
            "Select playlist",
            "Select previous playlist",
            "Select next playlist",
            "Display all songs",
            "Display songs in current playlist",
            "Add song to current playlist",
            "Remove song from current playlist",
            "Move song up in current playlist",
            "Move song down in current playlist",
            "Play song from current playlist",
            "Play next song from current playlist",
            "Play previous song from current playlist",
            "Exit",
        };
        while (true) {
            system("cls");
            try {
                ss.displayPlayer();

                int choice = Utility::get_choice(choices, 16);
                system("cls");

                cout << choices[choice - 1] << endl;

                switch (choice) {
                case 1:
                    ss.displayPlayLists();
                    break;
                case 2:
                    cout << "Enter Playlist title: ";
                    ss.createPlaylist(Utility::get_string());
                    cout << "Playlist created." << endl;
                    break;
                case 3:
                    ss.displayPlayLists();
                    cout << "Enter Playlist title: ";
                    ss.deletePlaylist(Utility::get_string());
                    cout << "Playlist deleted." << endl;
                    break;
                case 4:
                    ss.displayPlayLists();
                    cout << "Enter Playlist title: ";
                    ss.selectPlaylist(Utility::get_string());
                    cout << "Playlist selected." << endl;
                    break;
                case 5:
                    ss.previousPlaylist();
                    cout << "Previous playlist selected." << endl;
                    break;
                case 6:
                    ss.nextPlaylist();
                    cout << "Next playlist selected." << endl;
                    break;
                case 7:
                    ss.displaySongs();
                    break;
                case 8:
                    ss.displaySongsInCurrentPlaylist();
                    break;
                case 9:
                    ss.displaySongs();
                    cout << "Enter Song title: ";
                    ss.addSongToCurrentPlaylist(Utility::get_string());
                    cout << "Song added to playlist." << endl;
                    break;
                case 10:
                    ss.displaySongsInCurrentPlaylist();
                    cout << "Enter Song title: ";
                    ss.removeSongFromCurrentPlaylist(Utility::get_string());
                    cout << "Song removed from playlist." << endl;
                    break;
                case 11:
                    ss.displaySongsInCurrentPlaylist();
                    cout << "Enter Song title: ";
                    ss.moveSongUpInCurrentPlaylist(Utility::get_string());
                    cout << "Song moved up in playlist." << endl;
                    break;
                case 12:
                    ss.displaySongsInCurrentPlaylist();
                    cout << "Enter Song title: ";
                    ss.moveSongDownInCurrentPlaylist(Utility::get_string());
                    cout << "Song moved down in playlist." << endl;
                    break;
                case 13:
                    ss.displaySongsInCurrentPlaylist();
                    cout << "Enter Song title: ";
                    ss.playSongFromCurrentPlaylist(Utility::get_string());
                    cout << "Song playing." << endl;
                    break;
                case 14:
                    ss.nextSong();
                    cout << "Next song playing." << endl;
                    break;
                case 15:
                    ss.previousSong();
                    cout << "Previous song playing." << endl;
                    break;
                case 16:
                    return 0;
                default:
                    throw "Invalid choice";
                }
            } catch (const char* e) {
                cout << e << endl;
            }
            system("pause");
        }
    } catch (const char* e) {
        cout << e << endl;
    }
    return 0;
}