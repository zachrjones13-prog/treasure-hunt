class Space:
    """represent one location in the dungeon."""

    def __init__(self):
        """initialize the space."""
        self.is_wall = False
        self.objects = []

    def get_symbol(self):
        """return the symbol for this space."""
        if self.is_wall:
            return "#"
        return "."

class Dungeon:
    """represent the dungeon using a grid of spaces."""

    def __init__(self, width, height):
        """create a grid of independent space objects."""
        self.width = width
        self.height = height
        self.grid = []

        for y in range(height):
            row = []
            for x in range(width):
                row.append(Space())
            self.grid.append(row)

    def is_valid_position(self, x, y):
        """check if a position is inside the dungeon."""
        return 0 <= x < self.width and 0 <= y < self.height

    def get_space(self, x, y):
        """return the space at a position."""
        if self.is_valid_position(x, y):
            return self.grid[y][x]
        return None

    def set_wall(self, x, y):
        """set a valid space as a wall."""
        space = self.get_space(x, y)

        if space is None:
            return False

        space.is_wall = True
        return True

    def display(self):
        """print the dungeon."""
        for row in self.grid:
            for space in row:
                print(space.get_symbol(), end=" ")
            print()


def main():
    """create and display the dungeon."""
    dungeon = Dungeon(10, 10)

    # create the outside walls
    for x in range(10):
        dungeon.set_wall(x, 0)
        dungeon.set_wall(x, 9)

    for y in range(10):
        dungeon.set_wall(0, y)
        dungeon.set_wall(9, y)

    # create interior walls
    dungeon.set_wall(2, 2)
    dungeon.set_wall(3, 2)
    dungeon.set_wall(5, 3)
    dungeon.set_wall(5, 4)
    dungeon.set_wall(3, 6)
    dungeon.set_wall(4, 6)

    # display the dungeon
    dungeon.display()

    # test the dungeon
    print("\ntesting:")
    print(dungeon.get_space(0, 0) is not None)
    print(dungeon.get_space(-1, 0))
    print(dungeon.get_space(10, 0))
    print(dungeon.set_wall(0, 10))

    # test a separate dungeon
    small_dungeon = Dungeon(4, 3)
    small_dungeon.set_wall(1, 1)

    print("\nsmall dungeon:")
    small_dungeon.display()


if __name__ == "__main__":
    main()
