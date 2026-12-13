board=[
    {'A','?','R','T'},
    {'N','B','O','L'},
    {'E','D','L','E'},
    {'?','?','?','?'},
    {'S','Q','A','T'}
]
word='ABORT'
def find(board,word):
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j]==word[0]:
                if help(board,word,i,j,0):
                    return True
    return False
def help(board,word,i,j,index):
    if index==len(word):
        return True
    if i<0 or i>=len(board) or j<0 or j>=len(board[i]) or board[i][j]!=word[index]:
        return False
    temp=board[i][j]
    board[i][j]='?'
    found=help(board,word,i+1,j,index+1) or help(board,word,i-1,j,index+1) or help(board,word,i,j+1,index+1) or help(board,word,i,j-1,index+1)
    board[i][j]=temp
    return found
print(find(board,word))






