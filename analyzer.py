from fen_reader import read_fen
from material_evaluator import MaterialCountEvaluator
from pawn_majority import pawn_majority

raw_board = read_fen("2k5/2r5/6p1/8/6P1/2N5/2K5/8").raw_board
mc = MaterialCountEvaluator()
wv, bv = mc.evaluate_material_value(raw_board)
description = mc.describe_material(wv, bv)

print(description)

pawny_board = read_fen("4k3/8/pp6/8/8/8/4PPP1/3K4")
print(pawn_majority(pawny_board))
