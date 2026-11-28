# GoKart for the TI-84 Evo
# A Python prototype based on Mike Brunner's original GoKart.
from random import randint
from time import monotonic
import ti_draw
from ti_draw import set_color, set_window
from ti_system import get_key, wait_key

# The Evo fills the interior of an outline. The desktop shim fills the
# requested pixel area directly and does not expose get_screen_dim().
_native_fill_rect = ti_draw.fill_rect
_native_draw_text = ti_draw.draw_text
IS_EVO = hasattr(ti_draw, "get_screen_dim")
if IS_EVO:
    def fill_rect(x, y, width, height):
        _native_fill_rect(x - 1, y - 1, width + 1, height + 1)

    def draw_text(x, y, message):
        # The Evo anchors text below the glyphs. Use a top edge in the game.
        _native_draw_text(x, y + 17, message)
else:
    fill_rect = _native_fill_rect
    draw_text = _native_draw_text

VERSION = "0.1.0-alpha"
SPLASH_PALETTE = {
    ".": (13, 20, 36), "g": (34, 48, 68), "m": (57, 76, 97),
    "t": (12, 15, 25), "w": (75, 97, 119), "d": (15, 78, 130),
    "b": (17, 133, 192), "c": (45, 194, 238), "h": (164, 236, 251),
    "a": (222, 121, 42), "y": (252, 205, 71), "s": (249, 248, 227),
    "r": (237, 80, 73),
}
# Original pixel art. Each character selects one color from the palette.
SPLASH_KART = (
    "..........................................................",
    ".............................tttttt....................ccc",
    "............................tyssssst...............ccc....",
    "...........................tyssssssstt........cccc........",
    "..........................ttyssssydhhht...cccc............",
    "..........................tyyyyyyhhhhht..................m",
    ".............mm...........tyyyyddddddddt.............mmmmm",
    "........mmmmm............attayaddddddaatccccccb.mmmmmmgggg",
    ".mmmmmm..........tttttt..aatttaaaaaaasthhhhhhcccmggggggggg",
    ".m..............ttttttdtayyyyyytttttsssshhhhhhhcccgggggggg",
    "............aa.ttbccccccayyyyyyyyyyyssshhhhhhhhhhcscgggggg",
    ".......aaaaa...tdbbbcccccyyyyyyyyyyyyccccccchcccssssbggggg",
    ".aaaaaa......yy.rrrrbbcccctaayaaaatytccccccccsssssbmmmgggg",
    ".a........yyy...drrrrrrbbbbttttattcdbbbbbbbbbbbsbmmmmggggg",
    ".....yyyy........rrrrrbbbbdddddtddddbbbbbbbbbbmmmmmmmggggm",
    ".....y.......mmmmddddddddddddddddddddbbbbdddddmmmmmggmmmmm",
    ".........mmmmmgggdddddddddddddddddddddddddddddmmmmmmmmgggg",
    "....mmmmmmgggggggtwwwwwwwttdddddddddddddddddddtttmmggggggg",
    "mmmmmggggggggggggtwwwwwwwtttttdddddddddddddwwwtttggggggggg",
    "mgggggggggggggsgttwwwwwwwtttttttttggtttttwttttttgggggggggg",
    "gggggggggagggyggttwwwwwtttttttgggggggtttttttttgggggggggggg",
    "gggggggggggaggggggtttwttttttggggggggggtttttttggggggggggggg",
    "ggggggggggggmmmmmttttttttttggggggggggggggggggggggggggggggg",
    "gggggggmmmmmmttttttttggggtgggggggggggggggggggggggggggggggg",
    "ggmmmmmmgggggggggggggggggggggggggggggggggggggggggggggggggg",
)

WIDTH = 320
HEIGHT = 210
HUD = 30
BAND = 20
ROWS = (HEIGHT - HUD) // BAND
HALF_ROAD = 47
DRIVABLE_HALF = HALF_ROAD - 2
CURB_WIDTH = 0 if IS_EVO else 2
ROAD_EDGE = DRIVABLE_HALF + CURB_WIDTH
HALF_KART = 8
STEER = 12
OIL_HALF = 8
OIL_LOCK_FRAMES = 3
OIL = (11, 10, 21)
LEFT, RIGHT, PAUSE, ENTER, CLEAR = 24, 26, 21, 105, 45
MENU_KEY_QUIET = 0.65
CLASSIC_KEY = 82
CLASSIC_NAME = "Retro"
CLASSIC_COLS, CLASSIC_ROWS = 16, 8
CLASSIC_PIXEL = 2
CLASSIC_CELL_WIDTH, CLASSIC_CELL_HEIGHT = 6 * CLASSIC_PIXEL, 8 * CLASSIC_PIXEL
CLASSIC_KART_ROW = 5  # Sixth line, as in the original 150cc mode.
CLASSIC_INTERVAL = 0.16
CLASSIC_PAPER, CLASSIC_INK = (255, 255, 255), (0, 0, 0)
# Internal cell marker for the hand-drawn TI-83 transpose glyph.
CLASSIC_KART = "\x01"

# Classic uses a 5-by-7 bitmap inside each 6-by-8 LCD cell. Each mask
# represents one row, with the highest of its five bits at the left.
CLASSIC_FONT = {
    CLASSIC_KART: (14, 4, 4, 4, 0, 0, 0),
    "!": (4, 4, 4, 4, 4, 0, 4),
    "(": (2, 4, 8, 8, 8, 4, 2),
    ")": (8, 4, 2, 2, 2, 4, 8),
    ".": (0, 0, 0, 0, 0, 0, 4),
    "*": (0, 21, 14, 31, 14, 21, 0),
    "+": (0, 4, 4, 31, 4, 4, 0),
    ",": (0, 0, 0, 0, 0, 4, 8),
    "-": (0, 0, 0, 31, 0, 0, 0),
    "0": (14, 17, 19, 21, 25, 17, 14),
    "1": (4, 12, 4, 4, 4, 4, 14),
    "2": (14, 17, 1, 2, 4, 8, 31),
    "3": (31, 2, 4, 2, 1, 17, 14),
    "4": (2, 6, 10, 18, 31, 2, 2),
    "5": (31, 16, 30, 1, 1, 17, 14),
    "6": (6, 8, 16, 30, 17, 17, 14),
    "7": (31, 1, 2, 4, 8, 8, 8),
    "8": (14, 17, 17, 14, 17, 17, 14),
    "9": (14, 17, 17, 15, 1, 2, 12),
    ":": (0, 6, 6, 0, 6, 6, 0),
    "?": (14, 17, 1, 2, 4, 0, 4),
    "A": (14, 17, 17, 31, 17, 17, 17),
    "B": (30, 17, 17, 30, 17, 17, 30),
    "C": (14, 17, 16, 16, 16, 17, 14),
    "D": (30, 17, 17, 17, 17, 17, 30),
    "E": (31, 16, 16, 30, 16, 16, 31),
    "F": (31, 16, 16, 30, 16, 16, 16),
    "G": (14, 17, 16, 23, 17, 17, 15),
    "H": (17, 17, 17, 31, 17, 17, 17),
    "I": (14, 4, 4, 4, 4, 4, 14),
    "J": (7, 2, 2, 2, 2, 18, 12),
    "K": (17, 18, 20, 24, 20, 18, 17),
    "L": (16, 16, 16, 16, 16, 16, 31),
    "M": (17, 27, 21, 21, 17, 17, 17),
    "N": (17, 25, 21, 19, 17, 17, 17),
    "O": (14, 17, 17, 17, 17, 17, 14),
    "P": (30, 17, 17, 30, 16, 16, 16),
    "Q": (14, 17, 17, 17, 21, 18, 13),
    "R": (30, 17, 17, 30, 20, 18, 17),
    "S": (15, 16, 16, 14, 1, 1, 30),
    "T": (31, 4, 4, 4, 4, 4, 4),
    "U": (17, 17, 17, 17, 17, 17, 14),
    "V": (17, 17, 17, 17, 17, 10, 4),
    "W": (17, 17, 17, 21, 21, 21, 10),
    "X": (17, 17, 10, 4, 10, 17, 17),
    "Y": (17, 17, 10, 4, 4, 4, 4),
    "Z": (31, 1, 2, 4, 8, 16, 31),
    "[": (14, 8, 8, 8, 8, 8, 14),
    "b": (16, 16, 22, 25, 17, 17, 30),
}
CLASSIC_GLYPH_RECTS = {}

GRASS = (33, 104, 70)
ROAD = (48, 52, 62)
CURB = (235, 230, 211)
STRIPE = (231, 188, 65)
PANEL = (20, 29, 44)
WHITE = (246, 248, 249)
KART = (45, 194, 238)
RED = (231, 66, 59)
GREEN = (65, 216, 118)
DUST = (198, 170, 124)
DUST_LIGHT = (224, 205, 165)

# Class, seconds per road step, and kart row (zero at the top).
CLASSES = (("50cc", 0.36, 2), ("100cc", 0.28, 3), ("150cc", 0.21, 4))
current_color = None


def color(rgb):
    global current_color
    if rgb != current_color:
        set_color(*rgb)
        current_color = rgb


def centered(y, message):
    draw_text((WIDTH - 10 * len(message)) // 2, y, message)


def screen(title, lines):
    color(PANEL)
    fill_rect(0, 0, WIDTH, HEIGHT)
    color(WHITE)
    centered(29, title)
    for number, line in enumerate(lines):
        centered(70 + 23 * number, line)


def wait_for(keys, ignore_repeat=0):
    if ignore_repeat in keys:
        # The Evo can return zero between repeats of a key that's still held.
        quiet_until = monotonic() + MENU_KEY_QUIET
        while monotonic() < quiet_until:
            key = get_key(0)
            if key == ignore_repeat:
                quiet_until = monotonic() + MENU_KEY_QUIET
            elif key in keys:
                return key
    while True:
        key = wait_key()
        if key in keys:
            return key


def choose_class(ignore_repeat=0):
    screen("GOKART", ("1  50cc     2  100cc", "3  150cc    4  " + CLASSIC_NAME,
                      "Arrows steer   2nd pauses", "CLEAR exits"))
    return wait_for((92, 93, 94, CLASSIC_KEY, CLEAR), ignore_repeat)


def draw_road(road, phase, start=0, stop=ROWS):
    color(GRASS)
    for row in range(start, stop):
        y = HUD + row * BAND
        left = road[row] - ROAD_EDGE
        right = road[row] + ROAD_EDGE
        fill_rect(0, y, left, BAND)
        fill_rect(right, y, WIDTH - right, BAND)

    color(ROAD)
    for row in range(start, stop):
        fill_rect(road[row] - ROAD_EDGE, HUD + row * BAND,
                  2 * ROAD_EDGE, BAND)

    if CURB_WIDTH:
        color(CURB)
        for row in range(start, stop):
            y = HUD + row * BAND
            fill_rect(road[row] - ROAD_EDGE, y, CURB_WIDTH, BAND)
            fill_rect(road[row] + DRIVABLE_HALF, y, CURB_WIDTH, BAND)

    color(STRIPE)
    for row in range(start + (phase - start) % 2, stop, 2):
        fill_rect(road[row] - 1, HUD + row * BAND + 6, 2, 8)


def scroll_road(previous, road, phase, poll_key=None):
    # Repaint just the strips swept by the curbs and the small center dashes.
    color(GRASS)
    for row in range(ROWS):
        delta = road[row] - previous[row]
        y = HUD + row * BAND
        if delta > 0:
            fill_rect(previous[row] - ROAD_EDGE, y, delta, BAND)
        elif delta < 0:
            fill_rect(road[row] + ROAD_EDGE, y, -delta, BAND)
        if delta and poll_key:
            poll_key()

    color(ROAD)
    for row in range(ROWS):
        delta = road[row] - previous[row]
        y = HUD + row * BAND
        if delta > 0:
            fill_rect(previous[row] + DRIVABLE_HALF, y, delta, BAND)
        elif delta < 0:
            fill_rect(road[row] - DRIVABLE_HALF, y, -delta, BAND)
        if delta and poll_key:
            poll_key()
    for row in range(1 - phase, ROWS, 2):
        fill_rect(previous[row] - 1, HUD + row * BAND + 6, 2, 8)
        if poll_key:
            poll_key()

    if CURB_WIDTH:
        color(CURB)
        for row in range(ROWS):
            if road[row] != previous[row]:
                y = HUD + row * BAND
                fill_rect(road[row] - ROAD_EDGE, y, CURB_WIDTH, BAND)
                fill_rect(road[row] + DRIVABLE_HALF, y, CURB_WIDTH, BAND)

    color(STRIPE)
    for row in range(phase, ROWS, 2):
        fill_rect(road[row] - 1, HUD + row * BAND + 6, 2, 8)
        if poll_key:
            poll_key()


def draw_kart(x, row):
    y = HUD + row * BAND + 3
    color(PANEL)
    for offset in (-8, 5):
        fill_rect(x + offset, y + 1, 3, 4)
        fill_rect(x + offset, y + 9, 3, 5)
    color(KART)
    fill_rect(x - 5, y, 10, 14)
    color(PANEL)
    fill_rect(x - 3, y + 5, 6, 5)


def wait_frame(seconds):
    deadline = monotonic() + seconds
    while monotonic() < deadline:
        if get_key(0) == CLEAR:
            return False
    return True


def start_lights():
    for lit in range(1, 5):
        color(PANEL)
        fill_rect(111, 106, 98, 44)
        for lamp in range(3):
            if lit == 4:
                color(GREEN)
            elif lamp < lit:
                color(RED)
            else:
                color(ROAD)
            fill_rect(124 + 27 * lamp, 113, 18, 14)
        color(WHITE)
        centered(131, "GO!" if lit == 4 else "READY")
        if not wait_frame(0.42 if lit == 4 else 0.55):
            return False
    return True


def stage_oil_frames(stage):
    minimum = 1 if stage <= 3 else 2 if stage <= 5 else 3
    total = randint(minimum, minimum + 1)
    # Each stage lasts 100 frames. Separate the randomized spawn windows.
    return [randint(slot * 100 // total + 5,
                    (slot + 1) * 100 // total - 10)
            for slot in range(total)]


def draw_oil(slicks, start=0, stop=ROWS, ink=OIL):
    painted = False
    for row in range(start, stop):
        slick = slicks[row]
        if slick is not None:
            if not painted:
                color(ink)
                painted = True
            fill_rect(slick[0] - OIL_HALF, HUD + row * BAND + 7,
                      2 * OIL_HALF, 6)


def hit_oil(x, slick, half_width=HALF_KART):
    return slick is not None and abs(x - slick[0]) < half_width + OIL_HALF


def oil_effect(x, slick):
    """Return a sideways shift, zero for a lockout, or None for no hit."""
    if hit_oil(x, slick) and not slick[1]:
        slick[1] = True
        if randint(0, 1) == 0:
            return 0
        direction = -1 if randint(0, 1) == 0 else 1
        return direction * randint(1, 2) * STEER
    return None


def draw_dust(x, row, direction, frame):
    y = HUD + row * BAND + 9
    drift = frame * 3
    color(DUST)
    fill_rect(x - direction * (10 + drift) - 4, y - 4, 8, 7)
    fill_rect(x - direction * (17 + drift) - 3, y + 2, 6, 5)
    color(DUST_LIGHT)
    fill_rect(x - direction * (23 + drift) - 2, y - 4 - frame, 4, 4)


def draw_ambulance(x, y, light, turn=0):
    def part(dx, dy, width, height):
        if turn == 1:
            fill_rect(x + 10 - dy - height, y + dx + 10, height, width)
        elif turn == 2:
            fill_rect(x - dx - width, y + BAND - dy - height, width, height)
        elif turn == 3:
            fill_rect(x + dy - 10, y + 10 - dx - width, height, width)
        else:
            fill_rect(x + dx, y + dy, width, height)

    color(PANEL)
    for offset in (-10, 7):
        part(offset, 4, 3, 4)
        part(offset, 14, 3, 4)
    color(WHITE)
    part(-7, 0, 14, 20)
    color(KART)
    part(-5, 2, 10, 3)
    color(RED)
    part(-1, 9, 3, 8)
    part(-4, 12, 9, 2)
    part(-6 if light else 2, 6, 4, 2)


def rescue(road, slicks, phase, x, impact_x, row):
    def restore_band(band):
        draw_road(road, phase, band, band + 1)
        draw_oil(slicks, band, band + 1)

    def spin_out(band):
        for frame in range(4):
            restore_band(band)
            draw_ambulance(road[band], HUD + band * BAND, frame % 2,
                           turn=(frame + 1) % 4 if frame < 3 else 1)
            if not wait_frame(0.18):
                return False
        return True

    center = road[row]
    direction = -1 if impact_x < center else 1
    parked_x = center + direction * (HALF_ROAD + HALF_KART + 4)
    parked_x = max(HALF_KART, min(WIDTH - HALF_KART, parked_x))

    # Freeze the road and ease the kart over the curb as the dust spreads.
    draw_road(road, phase)
    draw_oil(slicks)
    for frame in range(1, 5):
        skid_x = x + (parked_x - x) * frame // 4
        restore_band(row)
        draw_dust(skid_x, row, direction, frame)
        draw_kart(skid_x, row)
        if not wait_frame(0.11):
            return False

    # Follow the middle of the road and pull up one band behind the kart.
    stop_y = HUD + (row + 1) * BAND
    restore_band(row)
    draw_kart(parked_x, row)
    previous_row = ROWS - 1
    for y in range(HEIGHT - BAND, stop_y, -BAND):
        approach_row = (y - HUD) // BAND
        if approach_row != previous_row:
            restore_band(previous_row)
        if hit_oil(road[approach_row], slicks[approach_row], 10):
            return spin_out(approach_row)
        draw_ambulance(road[approach_row], y, approach_row % 2)
        previous_row = approach_row
        if not wait_frame(0.10):
            return False

    restore_band(previous_row)
    stop_x = road[row + 1]
    if hit_oil(stop_x, slicks[row + 1], 10):
        return spin_out(row + 1)
    for frame in range(4):
        draw_ambulance(stop_x, stop_y, frame % 2)
        if not wait_frame(0.22):
            return False
    return True


def stage_for(score):
    return 1 + score // 1000


def score_pun(name, score):
    if name == CLASSIC_NAME and score > 5000:
        return ("IN CLASS, HUH?", "NICE PRIORITIES!")
    if score < 500:
        if name == CLASSIC_NAME:
            return ("WELCOME TO 1998!",)
        return ("GOT INSURANCE?" if name == "150cc" else "CRASH AND BURN!",)
    if name == "50cc":
        return ("TRY 100CC NEXT!",)
    if name == "150cc" and score > 5000:
        return ("YOU'RE A TRACK STAR!",)
    if score > 2000:
        return ("KART ATTACK!",)
    if score > 1000:
        return ("ON A ROLL!",)
    return ("WHEEL DONE!",)


def draw_hud(name, score):
    color(PANEL)
    fill_rect(0, 0, WIDTH, HUD)
    color(WHITE)
    draw_text(9, 5, name)
    draw_text(90, 5, "PTS " + str(score))
    draw_text(230, 5, "STG " + str(stage_for(score)))


def update_hud(score, stage_changed):
    old_digits = str(score - 10)
    digits = str(score)
    first = 0
    last = len(digits)
    if len(old_digits) == last:
        while old_digits[first] == digits[first]:
            first += 1
        while old_digits[last - 1] == digits[last - 1]:
            last -= 1
    digit_x = 130 + 10 * first
    color(PANEL)
    fill_rect(digit_x, 0, 10 * (last - first), HUD)
    if stage_changed:
        fill_rect(270, 0, 50, HUD)
    color(WHITE)
    draw_text(digit_x, 5, digits[first:last])
    if stage_changed:
        draw_text(270, 5, str(stage_for(score)))


def on_road(x, center):
    return abs(x - center) + HALF_KART <= DRIVABLE_HALF


def advance(road, heading):
    if randint(0, 4) == 0:
        heading = randint(-11, 11)
    next_center = road[-1] + heading
    if next_center < 63 or next_center > WIDTH - 63:
        heading = -heading
        next_center = road[-1] + heading
    road.pop(0)
    road.append(next_center)
    return heading


def race(mode):
    name, interval, row = mode
    road = [WIDTH // 2] * ROWS
    slicks = [None] * ROWS
    oil_frames = stage_oil_frames(1)
    x = WIDTH // 2
    heading = 0
    score = 0
    phase = 0
    road_carry = 0
    pending = []
    locked_frames = 0

    def apply_oil(position):
        nonlocal locked_frames
        if on_road(position, road[row]):
            shift = oil_effect(position, slicks[row])
            if shift == 0:
                locked_frames = OIL_LOCK_FRAMES
                pending.clear()
            elif shift is not None:
                position += shift
        return position

    def capture_key():
        key = get_key(0)
        if locked_frames:
            return
        if key == CLEAR:
            pending.clear()
            pending.append(CLEAR)
        elif key == PAUSE and CLEAR not in pending:
            pending.clear()
            pending.append(PAUSE)
        elif key in (LEFT, RIGHT) and len(pending) < 2:
            if not pending or pending[0] in (LEFT, RIGHT):
                pending.append(key)

    poll_during_scroll = capture_key if IS_EVO else None
    color(GRASS)
    fill_rect(0, 0, WIDTH, HEIGHT)
    draw_road(road, phase)
    draw_kart(x, row)
    draw_hud(name, score)
    if not start_lights():
        return score
    draw_road(road, phase)
    draw_kart(x, row)
    deadline = monotonic() + interval

    while True:
        key = pending.pop(0) if pending else get_key(0)
        if locked_frames:
            key = 0
        if key == CLEAR:
            return score
        if key == PAUSE:
            screen("PAUSED", ("ENTER resumes", "CLEAR ends race"))
            if wait_for((ENTER, CLEAR)) == CLEAR:
                return score
            draw_road(road, phase)
            draw_oil(slicks)
            draw_kart(x, row)
            draw_hud(name, score)
            deadline = monotonic() + interval

        if key == LEFT or key == RIGHT:
            new_x = apply_oil(x + (STEER if key == RIGHT else -STEER))
            if not on_road(new_x, road[row]):
                rescue(road, slicks, phase, x, new_x, row)
                return score
            color(ROAD)
            fill_rect(x - HALF_KART, HUD + row * BAND + 3, 2 * HALF_KART, 14)
            # Restore the center stripe if the old kart covered it.
            restore_dash = row % 2 == phase and abs(road[row] - x) <= HALF_KART
            if restore_dash:
                color(STRIPE)
                fill_rect(road[row] - 1, HUD + row * BAND + 6, 2, 8)
            if restore_dash or hit_oil(x, slicks[row]):
                draw_oil(slicks, row, row + 1)
            if IS_EVO:
                capture_key()
            x = new_x
            draw_kart(x, row)
            if IS_EVO:
                capture_key()
            if pending:
                continue

        now = monotonic()
        if now >= deadline:
            # Move farther per redraw as stages increase. Shorter deadlines
            # alone cannot speed up a race when the display is the bottleneck.
            previous = road[:]
            previous_slicks = slicks[:]
            previous_x = x
            previous_stage = stage_for(score)
            lock_at_start = locked_frames
            road_carry += min(5, previous_stage - 1)
            steps = 1 + road_carry // 6
            road_carry %= 6
            phase = 1 - phase
            for step in range(steps):
                heading = advance(road, heading)
                slicks.pop(0)
                slick = None
                if step == 0 and score // 10 % 100 in oil_frames:
                    slick = [road[-1] + 24 * randint(-1, 1), False]
                slicks.append(slick)
                new_x = apply_oil(x)
                if not on_road(new_x, road[row]):
                    rescue(road, slicks, phase, x, new_x, row)
                    return score
                x = new_x
            # Award one increment per completed frame, even on a double step.
            score += 10
            deadline = now + interval
            stage_changed = stage_for(score) != previous_stage
            if stage_changed:
                oil_frames = stage_oil_frames(stage_for(score))
            draw_oil(previous_slicks, ink=ROAD)
            if x != previous_x:
                color(ROAD)
                fill_rect(previous_x - HALF_KART, HUD + row * BAND + 3,
                          2 * HALF_KART, 14)
            scroll_road(previous, road, phase, poll_during_scroll)
            draw_oil(slicks)
            if IS_EVO:
                capture_key()
            # The road edges stay outside a safe kart. Only a center dash
            # can overwrite it during a scroll.
            dash_x = road[row] if row % 2 == phase else previous[row]
            if (x != previous_x or abs(dash_x - x) <= HALF_KART
                    or hit_oil(x, previous_slicks[row]) or hit_oil(x, slicks[row])):
                draw_kart(x, row)
            update_hud(score, stage_changed)
            if IS_EVO:
                capture_key()
            # A hit during the scroll starts its three-frame count next frame.
            if lock_at_start and locked_frames <= lock_at_start:
                if locked_frames == 1:
                    while get_key(0):
                        pass
                locked_frames -= 1


def classic_glyph_rects(character):
    if character not in CLASSIC_GLYPH_RECTS:
        masks = CLASSIC_FONT.get(character)
        if masks is None:
            masks = CLASSIC_FONT.get(character.upper(), CLASSIC_FONT["?"])
        rectangles = []
        scale = CLASSIC_PIXEL
        top = 0
        while top < len(masks):
            mask = masks[top]
            bottom = top + 1
            while bottom < len(masks) and masks[bottom] == mask:
                bottom += 1
            column = 0
            while column < 5:
                if not mask & (16 >> column):
                    column += 1
                    continue
                end = column + 1
                while end < 5 and mask & (16 >> end):
                    end += 1
                rectangles.append((column * scale, top * scale,
                                   (end - column) * scale, (bottom - top) * scale))
                column = end
            top = bottom
        CLASSIC_GLYPH_RECTS[character] = rectangles
    return CLASSIC_GLYPH_RECTS[character]


def splash_text(y, message, pixel):
    if IS_EVO and pixel < 5:
        centered(y, message)
        return
    advance = 6 * pixel
    x = (WIDTH - advance * len(message) + pixel) // 2
    for character in message:
        if character != " ":
            for dx, dy, width, height in classic_glyph_rects(character):
                fill_rect(x + dx // CLASSIC_PIXEL * pixel, y + dy // CLASSIC_PIXEL * pixel,
                          width // CLASSIC_PIXEL * pixel, height // CLASSIC_PIXEL * pixel)
        x += advance


def title_screen():
    color(SPLASH_PALETTE["."])
    fill_rect(0, 0, WIDTH, HEIGHT)
    pixel = 4
    left = (WIDTH - len(SPLASH_KART[0]) * pixel) // 2
    spans = {ink: [] for ink in SPLASH_PALETTE if ink != "."}
    for row, pixels in enumerate(SPLASH_KART):
        start = 0
        while start < len(pixels):
            ink = pixels[start]
            end = start + 1
            while end < len(pixels) and pixels[end] == ink:
                end += 1
            if ink != ".":
                spans[ink].append((left + start * pixel, 53 + row * pixel, (end - start) * pixel))
            start = end
    for ink in spans:
        color(SPLASH_PALETTE[ink])
        for x, y, width in spans[ink]:
            fill_rect(x, y, width, pixel)

    color(SPLASH_PALETTE["y"])
    splash_text(10, "GOKART", 5)
    color(SPLASH_PALETTE["h"])
    splash_text(155, "ENTER TO START", 2)
    color(SPLASH_PALETTE["s"])
    splash_text(175, "V" + VERSION.upper(), 1)
    splash_text(190, "COPYRIGHT(C)2026 TITAN", 1)
    return wait_for((ENTER, CLEAR))


def draw_classic(lines, previous=None):
    blank = " " * CLASSIC_COLS
    rows = tuple((line + blank)[:CLASSIC_COLS] for line in lines)
    rows += (blank,) * (CLASSIC_ROWS - len(rows))
    left = (WIDTH - CLASSIC_COLS * CLASSIC_CELL_WIDTH) // 2
    right = left + CLASSIC_COLS * CLASSIC_CELL_WIDTH
    top = (HEIGHT - CLASSIC_ROWS * CLASSIC_CELL_HEIGHT) // 2
    if previous is None:
        color(CLASSIC_PAPER)
        fill_rect(0, 0, WIDTH, HEIGHT)
        previous = (blank,) * CLASSIC_ROWS

    erases = []
    draws = []
    for row, line in enumerate(rows):
        old = previous[row]
        if line == old:
            continue
        y = top + row * CLASSIC_CELL_HEIGHT
        erase_start = None
        for column, character in enumerate(line):
            x = left + column * CLASSIC_CELL_WIDTH
            if character != old[column]:
                if character != " ":
                    draws.append((x, y, character))
                if old[column] != " ":
                    if erase_start is None:
                        erase_start = x
                    continue
            # Combine adjacent changed cells into a single erase.
            if erase_start is not None:
                erases.append((erase_start, y, x - erase_start))
                erase_start = None
        if erase_start is not None:
            erases.append((erase_start, y, right - erase_start))

    if erases:
        color(CLASSIC_PAPER)
        for x, y, width in erases:
            fill_rect(x, y, width, CLASSIC_CELL_HEIGHT)
    if draws:
        color(CLASSIC_INK)
        for x, y, character in draws:
            for dx, dy, width, height in classic_glyph_rects(character):
                fill_rect(x + dx, y + dy, width, height)
    return rows


def classic_splash():
    # Layout and credits from the recovered TI-83 v83.1 title screen.
    lines = ["", "    +------+", "    !      !", "    !      !",
             "    !      !", "    +------+", "", ""]
    previous = draw_classic(lines)
    for row, title in ((2, "GOKART"), (3, "BY"), (4, "MIKE")):
        if not wait_frame(0.12):
            return CLEAR
        column = (CLASSIC_COLS - len(title)) // 2
        lines[row] = lines[row][:column] + title + lines[row][column + len(title):]
        previous = draw_classic(lines, previous)
    if not wait_frame(0.12):
        return CLEAR
    lines[6] = "COPYRIGHT(C)2000"
    lines[7] = "   HAILSTORM!"
    draw_classic(lines, previous)
    return ENTER if wait_frame(1.5) else CLEAR


def draw_classic_evo(lines, previous=None, poll_key=None):
    # Use one native text call per changed row so decorative glyphs do not
    # compete with steering for dozens of individual drawing calls.
    rows = tuple(line[:CLASSIC_COLS].rstrip() for line in lines)
    rows += ("",) * (CLASSIC_ROWS - len(rows))
    cell_width, row_height = 10, 20
    width = CLASSIC_COLS * cell_width
    left = (WIDTH - width) // 2
    top = (HEIGHT - CLASSIC_ROWS * row_height) // 2
    if previous is None:
        color(CLASSIC_PAPER)
        fill_rect(0, 0, WIDTH, HEIGHT)
        previous = ("",) * CLASSIC_ROWS
    dirty = [row for row in range(CLASSIC_ROWS) if rows[row] != previous[row]]
    if not dirty:
        return rows

    color(CLASSIC_PAPER)
    for row in dirty:
        if previous[row]:
            fill_rect(left, top + row * row_height, width, row_height)
    color(CLASSIC_INK)
    for index, row in enumerate(dirty):
        line = rows[row]
        if line:
            y = top + row * row_height
            kart = line.find(CLASSIC_KART)
            text = line.replace(CLASSIC_KART, " ").rstrip()
            if text:
                draw_text(left, y, text)
            if kart >= 0:
                x = left + kart * cell_width
                fill_rect(x + 2, y + 3, 6, 2)
                fill_rect(x + 4, y + 5, 2, 5)
        if poll_key is not None and index % 2 == 1:
            poll_key()
    return rows


def classic_board(road, previous=None, sprites=(), poll_key=None):
    lines = []
    for edge, stage, opening in road:
        if opening is not None:
            lines.append(opening + " " * (CLASSIC_COLS - len(opening)))
            continue
        grass = "-" if stage else " "
        left = grass * edge
        right = grass * (CLASSIC_COLS - edge - 6)
        if stage:
            label = str(stage)
            if len(label) <= edge:
                left = label + left[len(label):]
            else:
                right = label[:len(right)] + right[len(label):]
        lines.append(left + ":    :" + right)
    for row, column, sprite in sprites:
        if column < 0:
            sprite = sprite[-column:]
            column = 0
        line = lines[row]
        lines[row] = line[:column] + sprite + line[column + len(sprite):]
    if IS_EVO:
        return draw_classic_evo(lines, previous, poll_key)
    return draw_classic(lines, previous)


def classic_rescue(road, x, previous):
    row = CLASSIC_KART_ROW
    spark = ((row, x, "*"),)
    previous = classic_board(road, previous, spark)
    if not wait_frame(0.14):
        return
    burst = tuple((line, x - 1, "***") for line in range(row - 1, row + 2))
    previous = classic_board(road, previous, burst)
    if not wait_frame(0.32):
        return
    previous = classic_board(road, previous, spark)
    if not wait_frame(0.14):
        return
    # Keep all three characters on screen when the crash is at the left wall.
    stop = max(0, x - 2)
    for left in range(-2, stop):
        previous = classic_board(road, previous, ((row, left, "[+b"),))
        if not wait_frame(0.13):
            return
    classic_board(road, previous, ((row, stop, "[+b"),))
    wait_frame(1.5)


def classic_race():
    row = CLASSIC_KART_ROW
    x = 7
    score = 0
    previous = None
    pending = 0

    def capture_key():
        nonlocal pending
        if not pending:
            key = get_key(0)
            if key in (LEFT, RIGHT, PAUSE, CLEAR):
                pending = key

    draw_countdown = draw_classic_evo if IS_EVO else draw_classic
    for lit in range(4):
        lamps = tuple(" !*! " if lamp < lit else " ! ! " for lamp in range(3))
        light = (" +-+",) + lamps + (" +-+",)
        previous = draw_countdown(light, previous)
        if not wait_frame(0.35):
            return score
    # The original writes the first road segment on the bottom row.
    road = [(5, 0, fragment) for fragment in light]
    road += [(5, 0, "")] * (CLASSIC_ROWS - len(road) - 1)
    road.append((5, 1, None))
    previous = classic_board(road, previous, ((row, x, CLASSIC_KART),))
    deadline = monotonic() + CLASSIC_INTERVAL
    while True:
        key = pending or get_key(0)
        pending = 0
        if key == CLEAR:
            return score
        if key == PAUSE:
            draw_classic(("     PAUSED", "", "ENTER resumes", "CLEAR ends race"))
            if wait_for((ENTER, CLEAR)) == CLEAR:
                return score
            previous = classic_board(road, sprites=((row, x, CLASSIC_KART),))
            deadline = monotonic() + CLASSIC_INTERVAL
            continue

        steer = key in (LEFT, RIGHT)
        if steer:
            x += 1 if key == RIGHT else -1
        edge = road[row][0]
        if not edge < x < edge + 5:
            classic_rescue(road, x, previous)
            return score

        now = monotonic()
        scroll = now >= deadline
        if scroll:
            next_edge = max(1, min(9, road[-1][0] + randint(-1, 1)))
            road.append((next_edge, 0, None))
            road.pop(0)
            edge = road[row][0]
            if not edge < x < edge + 5:
                classic_rescue(road, x, previous)
                return score
            score += 10
            if score % 1000 == 0:
                road[-1] = (next_edge, stage_for(score), None)
            deadline = now + CLASSIC_INTERVAL
        if steer or scroll:
            previous = classic_board(road, previous, ((row, x, CLASSIC_KART),), capture_key)


def main():
    global current_color
    set_window()
    current_color = None
    if title_screen() == CLEAR:
        return
    ignore_repeat = 0
    while True:
        choice = choose_class(ignore_repeat)
        if choice == CLEAR:
            return
        classic = choice == CLASSIC_KEY
        if classic:
            name = CLASSIC_NAME
            start = classic_splash()
        else:
            mode = CLASSES[choice - 92]
            name = mode[0]
            screen(name, ("ENTER to start", "CLEAR for class menu"))
            start = wait_for((ENTER, CLEAR))
        if start == CLEAR:
            ignore_repeat = CLEAR
            continue
        ignore_repeat = 0
        score = classic_race() if classic else race(mode)
        pun = score_pun(name, score)
        details = ("Class: " + name, "Score: " + str(score),
                   "Stage: " + str(stage_for(score)))
        if classic:
            draw_classic(pun + ("",) + details + ("", "ENTER for menu"))
        else:
            screen(pun[0], pun[1:] + details + ("ENTER for class menu",))
        wait_for((ENTER,))


main()
