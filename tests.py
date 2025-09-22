import unittest 
from maze import Maze 
class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 12
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10 ,win= None)
        self.assertEqual(
            len(m1.cells),
            num_cols,
        )
        self.assertEqual(
            len(m1.cells[0]),
            num_rows,
        )
    def test_maze_break_entrance_and_exit(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0 , num_rows, num_cols, 10, 10 ,win=None)
        self.assertEqual(
            m1.cells[0][0].walls[3],
            False,
        )
        self.assertEqual(
            m1.cells[num_rows - 1][num_cols - 1].walls[2],
            False,
        )
    def test_maze_reset_visited(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0, 0, num_rows, num_cols, 10, 10 ,win=None)
        for i in range(num_rows):
            for j in range(num_cols):
                self.assertEqual(
                    m1.cells[i][j].visited,
                    False,
                )



if __name__ == "__main__":
    unittest.main()
