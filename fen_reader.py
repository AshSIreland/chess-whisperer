from common import Colour, Piece, ChessPiece, Board

def get_colour_by_case(square: str):
	return Colour.White if square.isupper() else Colour.Black


def convert_fen_line(rank_num: int, line: str, pos_dict: dict):
	output = []
	
	for j_pos, square in enumerate(line):
		if square.isnumeric():
			output.extend([None] * int(square))
			continue
		# todo: convert to dictionary to avoid duplication
		elif square.lower() == 'p':
			piece = Piece.Pawn
			colour = get_colour_by_case(square)
		elif square.lower() == 'r':
			piece = Piece.Rook
			colour = get_colour_by_case(square)
		elif square.lower() == 'n':
			piece = Piece.Knight
			colour = get_colour_by_case(square)
		elif square.lower() == 'b':
			piece = Piece.Bishop
			colour = get_colour_by_case(square)
		elif square.lower() == 'q':
			piece = Piece.Queen
			colour = get_colour_by_case(square)
		elif square.lower() == 'k':
			piece = Piece.King
			colour = get_colour_by_case(square)
		else:
			raise Exception(f"Don't recognize letter: {square}")
		
		current_piece = ChessPiece(piece, colour)
		pos_dict[(piece, colour)] = (j_pos, rank_num)  # todo: use object as key
		output.append(current_piece)
		
	return output


def read_fen(fen: str):
	ranks = fen.split('/')
	if len(ranks) != 8:
		raise Exception("Didn't find the expected number of ranks in the FEN")
	piece_pos_dict = {}

	rank_vals = []
	for rank_num, rank in enumerate(ranks):
		rank_vals.append(convert_fen_line(rank_num, rank, piece_pos_dict))
	return Board(rank_vals, piece_pos_dict)
