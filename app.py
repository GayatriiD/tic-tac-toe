from flask import Flask, render_template, request, redirect, url_for, session, abort
class TicTacToeApp:
    def __init__(self):
        self.app = Flask(__name__)
        self.app.secret_key = 'black_pink_tic_tac_toe'  # For sessions
        
        # Define routes
        self.app.route('/')(self.index)
        self.app.route('/move', methods=['POST'])(self.move)
        self.app.route('/reset')(self.reset)
    
    def check_winner(self, board):
        # Check rows
        for row in board:
            if row[0] == row[1] == row[2] != '':
                return row[0]
        
        # Check columns
        for col in range(3):
            if board[0][col] == board[1][col] == board[2][col] != '':
                return board[0][col]
        
        # Check diagonals
        if board[0][0] == board[1][1] == board[2][2] != '':
            return board[0][0]
        if board[0][2] == board[1][1] == board[2][0] != '':
            return board[1][1]
        
        return None  # No winner
    
    def index(self):
        if 'board' not in session:
            session['board'] = [['' for _ in range(3)] for _ in range(3)]  # Initialize board
            session['turn'] = 'X'  # X starts
        board = session['board']
        turn = session['turn']
        winner = session.get('winner')
        return render_template('index.html', board=board, turn=turn, winner=winner)
    
    def move(self):
        if 'board' not in session or 'turn' not in session:
            abort(400)  # Bad request if session is not set
        row = int(request.form.get('row', -1))
        col = int(request.form.get('col', -1))
        board = session['board']
        turn = session['turn']
        
        if row not in range(3) or col not in range(3) or board[row][col] != '':
            return redirect(url_for('index'))  # Invalid move
        
        board[row][col] = turn
        session['board'] = board
        session['turn'] = 'O' if turn == 'X' else 'X'
        
        winner = self.check_winner(board)
        if winner:
            session['winner'] = winner
        elif all(board[i][j] != '' for i in range(3) for j in range(3)):
            session['winner'] = 'Tie'
        
        return redirect(url_for('index'))
    
    def reset(self):
        session.pop('board', None)
        session.pop('turn', None)
        session.pop('winner', None)
        return redirect(url_for('index'))

if __name__ == '__main__':
    app_instance = TicTacToeApp()
    app_instance.app.run(debug=True)
