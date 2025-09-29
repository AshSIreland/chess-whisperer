from enum import Enum


class Piece(Enum):
	Pawn = 1
	Knight = 2
	Bishop = 3
	Rook = 4
	Queen = 5
	King = 6

	
class Colour(Enum):
	White = 1
	Black = 2


class ChessPiece:
	def __init__(self, piece: Piece, colour: Colour):
		self._piece = piece
		self._colour = colour

	@property
	def MyPiece(self):
		return self._piece
	
	@property
	def MyColour(self):
		return self._colour

class Board:
	def __init__(self, raw_board: list, pos_map: dict):
		self._board = raw_board
		self._piece_pos = pos_map

	@property
	def raw_board(self):
		return self._board

	@property
	def piece_positions(self):
		return self._piece_pos

	def get_position(self, piece: Piece, colour: Colour):
		if (piece, colour) not in self._piece_pos:
			return None
		return self._piece_pos[(piece, colour)]
