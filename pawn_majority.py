from common import Board, Piece, Colour
from enum import Enum

def pawn_majority(board: Board):
    counts = pawn_count_by_side(board)
    return describe_pawn_majority(counts)

def pawn_count_by_side(board: Board):
    white_left, white_right, black_left, black_right = 0, 0, 0, 0

    raw_board = board.raw_board
    for row in raw_board:
        for i, square in enumerate(row):
            if square is not None:
                if square.MyPiece == Piece.Pawn:
                    if square.MyColour == Colour.White:
                        if i < 4:
                            white_left += 1
                        else:
                            white_right += 1
                    else:
                        if i < 4:
                            black_left += 1
                        else:
                            black_right += 1
    return [(white_left, white_right), (black_left, black_right)]


class BoardSide(Enum):
    QueenSide = 0
    KingSide = 1

side_name_dict = {
    BoardSide.QueenSide: "queen side",
    BoardSide.KingSide: "king side"
}

def count_side(pawn_counts: list, side: BoardSide) -> str:
    side_int = side.value
    side_name = side_name_dict[side]
    majority_count = abs(pawn_counts[0][side_int] - pawn_counts[1][side_int])
    if pawn_counts[0][side_int] > pawn_counts[1][side_int]:
        return f"white has a pawn majority on the {side_name} of {majority_count}. "
    elif pawn_counts[0][side_int] < pawn_counts[1][side_int]:
        return f"black has a pawn majority on the {side_name} of {majority_count}. "
    return ""

def describe_pawn_majority(pawn_counts: list) -> str:
    majority_description = ""
    majority_description += count_side(pawn_counts, BoardSide.QueenSide)
    majority_description += count_side(pawn_counts, BoardSide.KingSide)

    return majority_description
