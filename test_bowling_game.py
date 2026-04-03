import unittest
from bowling_game import BowlingGame


class TestBowlingGame(unittest.TestCase):


    def setUp(self):
        
        self.game = BowlingGame()

    def roll_many(self, rolls, pins):
       
        for _ in range(rolls):
            self.game.roll(pins)

    def roll_spare(self):
        
        self.game.roll(5)
        self.game.roll(5)

    def roll_strike(self):
       
        self.game.roll(10)

    def test_gutter_game(self):
        
        self.roll_many(20, 0)
        self.assertEqual(self.game.score(), 0)

    def test_all_ones(self):
        
        self.roll_many(20, 1)
        self.assertEqual(self.game.score(), 20)

    def test_one_spare(self):
       
        self.roll_spare()
        self.game.roll(3)
        self.roll_many(17, 0)
        self.assertEqual(self.game.score(), 16)

    def test_one_strike(self):
        
        self.roll_strike()
        self.game.roll(3)
        self.game.roll(4)
        self.roll_many(16, 0)
        self.assertEqual(self.game.score(), 24)

    def test_perfect_game(self):
       
        self.roll_many(12, 10)
        self.assertEqual(self.game.score(), 300)

    def test_all_open_frames(self):
        
        for _ in range(10):
            self.game.roll(3)
            self.game.roll(5)
        self.assertEqual(self.game.score(), 80)

    def test_two_consecutive_strikes(self):
        
        self.roll_strike()
        self.roll_strike()
        self.game.roll(4)
        self.game.roll(2)
        self.roll_many(14, 0)
        self.assertEqual(self.game.score(), 46)

    def test_tenth_frame_spare(self):
        
        self.roll_many(18, 0)
        self.game.roll(5)
        self.game.roll(5)
        self.game.roll(7)
        self.assertEqual(self.game.score(), 17)

    def test_tenth_frame_strike(self):
        
        self.roll_many(18, 0)
        self.game.roll(10)
        self.game.roll(7)
        self.game.roll(2)
        self.assertEqual(self.game.score(), 19)

    def test_invalid_roll_low(self):
        
        with self.assertRaises(ValueError):
            self.game.roll(-1)

    def test_invalid_roll_high(self):
      
        with self.assertRaises(ValueError):
            self.game.roll(11)


if __name__ == "__main__":
    unittest.main()