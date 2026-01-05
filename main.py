import sys


# """Parse and display cron expressions."""
class CronParser:
    FIELDS = {
        'minute': (0, 59),
        'hour': (0, 23),
        'day': (1, 31),
        'month': (1, 12),
        'weekday': (0, 6)
    }

    expression = None
    command = None
    sub_expressions = []
    results = {}

    def __init__(self, cron_expression):
        self.expression = cron_expression

        elements = cron_expression.split()

        if len(elements) < 6:
            raise ValueError("Cron expression must have exactly 5 fields and a command")

        self.sub_expressions = elements[:5]
        self.command = ' '.join(elements[5:])

    def parse(self):
        """Parse all sub expressions and set dictionary of results."""
        for i, field_name in enumerate(self.FIELDS):
            min_val, max_val = self.FIELDS[field_name]

            # Handle asterisk (all values)
            if self.sub_expressions[i] == '*':
                self.results[field_name] = list(range(min_val, max_val + 1))
                # print(field_name)
                # print(self.results[field_name])
                continue

            result = set()

            # Split by comma for multiple values
            parts = self.sub_expressions[i].split(',')

            for part in parts:
                # Handle step values (e.g., */5 or 10-20/2)
                if '/' in part:
                    range_part, step = part.split('/')
                    step = int(step)

                    if range_part == '*':
                        start, end = min_val, max_val
                    elif '-' in range_part:
                        start, end = map(int, range_part.split('-'))
                    else:
                        start = int(range_part)
                        end = max_val

                    result.update(range(start, end + 1, step))

                # Handle ranges (e.g., 10-15)
                elif '-' in part:
                    start, end = map(int, part.split('-'))
                    result.update(range(start, end + 1))

                # Handle single values
                else:
                    result.add(int(part))

            # Filter to valid range and sort
            valid_results = sorted([v for v in result if min_val <= v <= max_val])
            self.results[field_name] = valid_results

            # print(field_name)
            # print(self.results[field_name])

        return self.results

    def display(self):
        """Display the parsed cron expression in a table."""
        display = ''
        display += f"Cron Expression: {self.expression}\n"
        display += "=" * 70

        labels = {
            'minute': 'Minute',
            'hour': 'Hour',
            'day': 'Day of Month',
            'month': 'Month',
            'weekday': 'Day of Week'
        }

        for field_name in self.FIELDS:
            values = self.results[field_name]
            label = labels[field_name]

            display += f'\n{label:15}: '
            display += ' '.join(str(v) for v in values)

        display += f'\nCommand       : {self.command}'

        return display

if __name__ == '__main__':
    cron = ' '.join(sys.argv[1:])

    parser = CronParser(cron)
    parser.parse()
    print(parser.display())

