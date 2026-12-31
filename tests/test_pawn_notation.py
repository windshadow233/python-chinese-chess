import unittest

from cchess import Board, Move


class NumberedPawnTests(unittest.TestCase):
    def test_leading_pawn_on_one_crowded_file(self):
        board = Board("1R1cka3/4a4/9/9/p8/p8/p8/p8/9/4K4 b - - 9 5")
        move = board.parse_notation("一卒进1")
        self.assertEqual(move, Move.from_uci("a2a1"))
        self.assertEqual(board.move_to_notation(move), "前卒进1")

    def test_red_numbering_starts_on_the_right(self):
        board = Board("3a1kb2/2P1a1P1R/1RC6/n1N2PPc1/2b6/2B2pNr1/2P6/2n2App1/2p2K1p1/2B2ArC1 w - - 1 2")
        self.assertEqual(board.parse_notation("一兵平四"), Move.from_uci("g8f8"))
        self.assertEqual(board.parse_notation("三兵平六"), Move.from_uci("c8d8"))

    def test_black_numbering_starts_on_the_left(self):
        board = Board("3a5/5k3/b3P2Rb/9/9/5p3/3p5/9/3p1p1p1/2B1K2n1 b - - 9 6")
        self.assertEqual(board.parse_notation("一卒平5"), Move.from_uci("d1e1"))
        self.assertEqual(board.parse_notation("三卒平5"), Move.from_uci("f1e1"))

    def test_non_pawn_piece_cannot_use_numeric_prefix(self):
        with self.assertRaises(ValueError):
            Board().parse_notation("一车进一")
