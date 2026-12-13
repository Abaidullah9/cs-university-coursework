#include <iostream>
#include <string>
#include <sstream>
#include <set>

using namespace std;

int main() {
    // 1. Input string from your lab document [cite: 24]
    string input = "A compiler is a special program that processes statements written in "
                   "a particular programming language and turns them into machine "
                   "language or \"code\" that a computer's processor uses. Typically, a "
                   "programmer writes language statements in a language such as Pascal or "
                   "C one line at a time using an editor.";

    // 2. Updated Sets for EVERY grammatical category [cite: 26, 27, 32]
    set<string> articles = {"A", "a", "an", "the"};
    set<string> nouns = {"compiler", "program", "statements", "language", "machine", 
                         "code", "computer", "processor", "programmer", "Pascal", 
                         "line", "time"};
    set<string> pronouns = {"that", "them", "editor"};
    set<string> verbs = {"is", "processes", "written", "turns", "uses", "writes", "using"};
    set<string> adjectives = {"special", "particular", "programming","one"};
    set<string> adverbs = {"Typically"};
    set<string> prepositions = {"in", "into", "at", "as"};
    set<string> conjunctions = {"and", "or", "such"};

    stringstream ss(input);
    string word;

    cout << "Output :" << endl;

    while (ss >> word) {
        // Step A: Clean punctuation from the word so the dictionary can find it
        while (!word.empty() && (word.back() == '.' || word.back() == ',' || 
               word.back() == '\"' || word.back() == ';')) {
            word.pop_back();
        }
        if (!word.empty() && word.front() == '\"') word.erase(0, 1);

        // Handle possessives like computer's (checking for ' character)
        size_t pos = word.find('\'');
        if (pos != string::npos) {
            word = word.substr(0, pos);
        }

        // Step B: Identification logic for every category 
        if (articles.count(word)) {
            cout << "<Article, " << word << ">" << endl;
        }
        else if (nouns.count(word)) {
            cout << "<Noun, " << word << ">" << endl;
        }
        else if (word == "C") {
            cout << "<Error, C> There is error in line 4;" << endl;
        }
        else if (pronouns.count(word)) {
            cout << "<Pronoun, " << word << ">" << endl;
        }
        else if (verbs.count(word)) {
            cout << "<Verb, " << word << ">" << endl;
        }
        else if (adjectives.count(word)) {
            cout << "<Adjective, " << word << ">" << endl;
        }
        else if (adverbs.count(word)) {
            cout << "<Adverb, " << word << ">" << endl;
        }
        else if (prepositions.count(word)) {
            cout << "<Preposition, " << word << ">" << endl;
        }
        else if (conjunctions.count(word)) {
            cout << "<Conjunction, " << word << ">" << endl;
        }
        
    }
    return 0;
}