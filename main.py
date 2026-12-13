"""Write a home recipe line to /output/entry.txt."""

import os


def kitchen_output_dir():
    return '/output'

def serve_entry(line):
    output_dir = kitchen_output_dir()
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    with open(os.path.join(output_dir, 'entry.txt'), 'w') as f:
        f.write(line)

def home_dish_line():
    return "Dad's 'laksa': two-minute noodles saved by the last inch of coconut milk and shallots fried slow till the whole house forgives him — glasses fog, five stars at midnight."

if __name__ == '__main__':
    # Entry point: write the dish line to /output/entry.txt
    serve_entry(home_dish_line())