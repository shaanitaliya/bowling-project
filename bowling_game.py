"""
Bowling Game Implementation
A module for calculating bowling game scores.
"""


class BowlingGame:
    """
    Represents a single 10-pin bowling game.

    This class stores the result of each roll and calculates the final
    score according to standard ten-pin bowling rules.
    """

    def __init__(self):
        """
        Initialize a new bowling game.

        Attributes:
            rolls (list[int]): Stores the pins knocked down in each roll.
        """
        self.rolls = []

    def roll(self, pins):
        """
        Record a roll in the bowling game.

        Args:
            pins (int): Number of pins knocked down in a single roll.

        Raises:
            ValueError: If the number of pins is not between 0 and 10.
        """
        if pins < 0 or pins > 10:
            raise ValueError("Pins must be between 0 and 10.")
        self.rolls.append(pins)

    def score(self):
        """
        Calculate and return the total score for the bowling game.

        Returns:
            int: Total score for the game.
        """
        total_score = 0
        frame_index = 0

        for _ in range(10):
            if self._is_strike(frame_index):
                total_score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                total_score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                total_score += self._sum_of_balls_in_frame(frame_index)
                frame_index += 2

        return total_score

    def _is_strike(self, frame_index):
        """
        Check if the frame is a strike.

        Args:
            frame_index (int): Index of the first roll in the frame.

        Returns:
            bool: True if the frame is a strike, otherwise False.
        """
        return self.rolls[frame_index] == 10

    def _is_spare(self, frame_index):
        """
        Check if the frame is a spare.

        Args:
            frame_index (int): Index of the first roll in the frame.

        Returns:
            bool: True if the frame is a spare, otherwise False.
        """
        return self.rolls[frame_index] + self.rolls[frame_index + 1] == 10

    def _strike_bonus(self, frame_index):
        """
        Calculate the strike bonus.

        Args:
            frame_index (int): Index of the strike roll.

        Returns:
            int: Sum of the next two rolls.
        """
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index):
        """
        Calculate the spare bonus.

        Args:
            frame_index (int): Index of the first roll in the spare frame.

        Returns:
            int: Pins knocked down in the next roll.
        """
        return self.rolls[frame_index + 2]

    def _sum_of_balls_in_frame(self, frame_index):
        """
        Calculate the score for an open frame.

        Args:
            frame_index (int): Index of the first roll in the frame.

        Returns:
            int: Sum of the two rolls in the frame.
        """
        return self.rolls[frame_index] + self.rolls[frame_index + 1]