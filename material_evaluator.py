from common import Colour, Piece


class MaterialCountEvaluator:
	"""
	An evaluator that simply counts the material, based on the generally agreed piece values
	"""
	
	_piece_value = {
		Piece.Pawn : 1,
		Piece.Knight : 3,
		Piece.Bishop : 3,
		Piece.Rook : 5,
		Piece.Queen : 9,
		Piece.King : 0
	}
	
	
	def evaluate_material_value(self, raw_board: list):
		"""
		
		"""
		white_value = 0
		black_value = 0
		
		for row in raw_board:
			for square in row:
				if square is not None:
					value = self._piece_value[square.MyPiece]
					if square.MyColour == Colour.White:
						white_value += value
					else:
						black_value += value
		return white_value, black_value

	
	def describe_material(self, white_value, black_value):
		if white_value == black_value:
			return f"Material is equal at {white_value} points each"
		advantage_colour_str = "White" if white_value > black_value else "Black"
		diff = abs(white_value - black_value)
		return f"{advantage_colour_str} has a material advantage of {diff} points"