board = [
    ['A', '?', 'R', 'T'],
    ['N', 'B', 'O', 'L'],
    ['E', 'D', 'L', 'E'],
    ['S', 'Q', 'A', 'T']
]
word = 'ABORT'

def find_word(board, word):
    if not frequency_check(board, word):
        return False

    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == word[0] or board[i][j] == '?':
                path = []
                if find_word_helper(board, word, i, j, 0, path):
                    print(f"path: {path}")
                    return True
    return False

def find_word_helper(board, word, i, j, index, path):
    if index == len(word):
        return True
    if i < 0 or i >= len(board) or j < 0 or j >= len(board[i]) or (i, j) in path:
        return False
    if board[i][j] != word[index] and board[i][j] != '?':
        return False

    path.append((i, j))
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
    for x, y in directions:
        if find_word_helper(board, word, i + x, j + y, index + 1, path):
            return True
    path.pop()
    return False

def frequency_check(board, word):
    board_counter = {}
    word_counter = {}

    for row in board:
        for char in row:
            if char != '?':
                if char in board_counter:
                    board_counter[char] += 1
                else:
                    board_counter[char] = 1

    for char in word:
        if char in word_counter:
            word_counter[char] += 1
        else:
            word_counter[char] = 1

    wildcard_count = sum(row.count('?') for row in board)

    for char in word_counter:
        if word_counter[char] > board_counter.get(char, 0) + wildcard_count:
            return False
    return True

print(find_word(board, word))