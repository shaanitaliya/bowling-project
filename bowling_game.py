class BowlingGame:
   

    def __init__(self):
        
        self.rolls = []
        self.current_roll = 0

    def roll(self, pins):
        
        if pins < 0 or pins > 10:
            raise ValueError("Pins must be between 0 and 10.")

        self.rolls.append(pins)
        self.current_roll += 1

    def score(self):
        
        score = 0
        frame_index = 0

        for _ in range(10):
            if self._is_strike(frame_index):
                score += 10 + self._strike_bonus(frame_index)
                frame_index += 1
            elif self._is_spare(frame_index):
                score += 10 + self._spare_bonus(frame_index)
                frame_index += 2
            else:
                score += self._sum_of_balls_in_frame(frame_index)
                frame_index += 2

        return score

    def _is_strike(self, frame_index):
      
        return self.rolls[frame_index] == 10

    def _is_spare(self, frame_index):
       
        return self.rolls[frame_index] + self.rolls[frame_index + 1] == 10

    def _strike_bonus(self, frame_index):
       
        return self.rolls[frame_index + 1] + self.rolls[frame_index + 2]

    def _spare_bonus(self, frame_index):
       
        return self.rolls[frame_index + 2]

    def _sum_of_balls_in_frame(self, frame_index):
       
        return self.rolls[frame_index] + self.rolls[frame_index + 1]