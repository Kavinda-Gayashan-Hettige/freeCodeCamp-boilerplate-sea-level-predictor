import unittest
import sea_level_predictor


class SeaLevelTestCase(unittest.TestCase):
    def setUp(self):
        self.ax = sea_level_predictor.draw_plot()

    def test_plot_title(self):
        actual = self.ax.get_title()
        expected = 'Rise in Sea Level'
        self.assertEqual(actual, expected, 'Expected plot title to be "Rise in Sea Level".')

    def test_plot_labels(self):
        self.assertEqual(self.ax.get_xlabel(), 'Year', 'Expected xlabel to be "Year".')
        self.assertEqual(
            self.ax.get_ylabel(),
            'Sea Level (inches)',
            'Expected ylabel to be "Sea Level (inches)".',
        )

    def test_plot_lines(self):
        self.assertGreaterEqual(len(self.ax.get_lines()), 2, 'Expected at least two regression lines.')
        x_data_1 = self.ax.get_lines()[0].get_xdata()
        x_data_2 = self.ax.get_lines()[1].get_xdata()
        self.assertEqual(int(max(x_data_1)), 2050, 'First regression line should extend to 2050.')
        self.assertEqual(int(max(x_data_2)), 2050, 'Second regression line should extend to 2050.')
        self.assertEqual(int(min(x_data_2)), 2000, 'Second regression line should start at 2000.')


if __name__ == '__main__':
    unittest.main()