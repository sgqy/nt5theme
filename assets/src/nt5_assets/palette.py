"""The colors of the icons, near the system palette of Windows 2000."""

from dataclasses import dataclass


def rgb(text):
    return tuple(int(text[i : i + 2], 16) for i in (0, 2, 4))


@dataclass(frozen=True)
class Tone:
    """The colors of a solid object."""

    base: tuple  # the body
    light: tuple  # the bevel at the top and left
    dark: tuple  # the bevel at the bottom and right
    edge: tuple  # the outline at the top and left
    line: tuple  # the outline at the bottom and right


def tone(base, light, dark, edge, line="000000"):
    return Tone(rgb(base), rgb(light), rgb(dark), rgb(edge), rgb(line))


BLACK = rgb("000000")
WHITE = rgb("ffffff")
GRAY = rgb("808080")
SILVER = rgb("c0c0c0")
FACE = rgb("d4d0c8")
NAVY = rgb("0a246a")
BLUE = rgb("2050c8")
SKY = rgb("a6caf0")
TEAL = rgb("008080")
RED = rgb("c81010")
GREEN = rgb("008000")
LIME = rgb("30c030")
YELLOW = rgb("ffe030")
GOLD = rgb("c89000")
PURPLE = rgb("800080")
MAROON = rgb("800000")

PAPER = tone("ffffff", "ffffff", "d4d0c8", "808080")
MANILA = tone("ffe694", "fff8d8", "e8b84c", "a87820", "483000")
STEEL = tone("d4d0c8", "ffffff", "a09c94", "808080")
DARK_STEEL = tone("a0a0a0", "d8d8d8", "707070", "606060")
BLUE_TONE = tone("4878d8", "a6caf0", "1c48a0", "1c3c90", "001040")
SKY_TONE = tone("c4e0fc", "ffffff", "90b8e4", "5070a8", "102860")
TEAL_TONE = tone("40b0b0", "a8e8e8", "108080", "106868", "003030")
RED_TONE = tone("e83c30", "ff9c8c", "b01410", "a01010", "400000")
GREEN_TONE = tone("38b840", "a8f0a0", "108020", "107018", "003808")
YELLOW_TONE = tone("ffdc38", "fff8b0", "dca000", "a07000", "402c00")
ORANGE_TONE = tone("f89830", "ffd898", "d06808", "a85000", "481c00")
PURPLE_TONE = tone("b068d0", "e4c0f4", "803ca4", "682c88", "280838")
BROWN_TONE = tone("b87c40", "e0b078", "885018", "6c4010", "301800")
BLACK_TONE = tone("303030", "606060", "181818", "000000")
SCREEN_TONE = tone("0a50a0", "3c88d8", "083878", "404040")
