import unittest
from main import CronParser

class TestCronParser(unittest.TestCase):
    def test_single_number(self):
        cron = '1 1 1 1 1 /usr/bin/find'
        parser = CronParser(cron)
        parse = parser.parse()
        self.assertEqual({'minute': [1], 'hour': [1], 'day': [1], 'month': [1], 'weekday': [1]}, parse)
        display = parser.display()
        self.assertIn('Cron Expression: 1 1 1 1 1 /usr/bin/find\n======================================================================\nMinute         : 1\nHour           : 1\nDay of Month   : 1\nMonth          : 1\nDay of Week    : 1\nCommand       : /usr/bin/find', display)

    def test_asterisk(self):
        cron = '* * * * * /usr/bin/find'
        parser = CronParser(cron)
        parse = parser.parse()
        self.assertEqual({'minute': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59], 'hour': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23], 'day': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31], 'month': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 'weekday': [0, 1, 2, 3, 4, 5, 6]}, parse)
        display = parser.display()
        self.assertIn('Cron Expression: * * * * * /usr/bin/find\n======================================================================\nMinute         : 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59\nHour           : 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23\nDay of Month   : 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31\nMonth          : 1 2 3 4 5 6 7 8 9 10 11 12\nDay of Week    : 0 1 2 3 4 5 6\nCommand       : /usr/bin/find', display)

    def test_division(self):
        cron = '*/2 */2 */2 */2 */2 /usr/bin/find'
        parser = CronParser(cron)
        parse = parser.parse()
        self.assertEqual({'minute': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 54, 56, 58], 'hour': [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22], 'day': [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31], 'month': [1, 3, 5, 7, 9, 11], 'weekday': [0, 2, 4, 6]}, parse)
        display = parser.display()
        self.assertIn('Cron Expression: */2 */2 */2 */2 */2 /usr/bin/find\n======================================================================\nMinute         : 0 2 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50 52 54 56 58\nHour           : 0 2 4 6 8 10 12 14 16 18 20 22\nDay of Month   : 1 3 5 7 9 11 13 15 17 19 21 23 25 27 29 31\nMonth          : 1 3 5 7 9 11\nDay of Week    : 0 2 4 6\nCommand       : /usr/bin/find', display)

    def test_dash(self):
        cron = '1-5 1-5 1-5 1-5 1-5 /usr/bin/find'
        parser = CronParser(cron)
        parse = parser.parse()
        self.assertEqual({'minute': [1, 2, 3, 4, 5], 'hour': [1, 2, 3, 4, 5], 'day': [1, 2, 3, 4, 5], 'month': [1, 2, 3, 4, 5], 'weekday': [1, 2, 3, 4, 5]}, parse)
        display = parser.display()
        self.assertIn('Cron Expression: 1-5 1-5 1-5 1-5 1-5 /usr/bin/find\n======================================================================\nMinute         : 1 2 3 4 5\nHour           : 1 2 3 4 5\nDay of Month   : 1 2 3 4 5\nMonth          : 1 2 3 4 5\nDay of Week    : 1 2 3 4 5\nCommand       : /usr/bin/find', display)

    def test_comma(self):
        cron = '1-5,7-10 1-5,7-10 1-5,7-10 0-5,7-12 1-3,5-6 /usr/bin/find'
        parser = CronParser(cron)
        parse = parser.parse()
        self.assertEqual({'minute': [1, 2, 3, 4, 5, 7, 8, 9, 10], 'hour': [1, 2, 3, 4, 5, 7, 8, 9, 10], 'day': [1, 2, 3, 4, 5, 7, 8, 9, 10], 'month': [1, 2, 3, 4, 5, 7, 8, 9, 10, 11, 12], 'weekday': [1, 2, 3, 5, 6]}, parse)
        display = parser.display()
        self.assertIn('Cron Expression: 1-5,7-10 1-5,7-10 1-5,7-10 0-5,7-12 1-3,5-6 /usr/bin/find\n======================================================================\nMinute         : 1 2 3 4 5 7 8 9 10\nHour           : 1 2 3 4 5 7 8 9 10\nDay of Month   : 1 2 3 4 5 7 8 9 10\nMonth          : 1 2 3 4 5 7 8 9 10 11 12\nDay of Week    : 1 2 3 5 6\nCommand       : /usr/bin/find', display)

    def test_less_params(self):
        cron = '* * * /usr/bin/find'
        with self.assertRaises(Exception) as context:
            CronParser(cron)

        self.assertTrue('Cron expression must have exactly 5 fields and a command' in str(context.exception))

    def test_space_in_command(self):
        cron = '1 1 1 1 1 /usr/bin/find\ all'
        parser = CronParser(cron)
        parse = parser.parse()
        self.assertEqual({'minute': [1], 'hour': [1], 'day': [1], 'month': [1], 'weekday': [1]}, parse)
        display = parser.display()
        self.assertIn('Cron Expression: 1 1 1 1 1 /usr/bin/find\ all\n======================================================================\nMinute         : 1\nHour           : 1\nDay of Month   : 1\nMonth          : 1\nDay of Week    : 1\nCommand       : /usr/bin/find\ all', display)
