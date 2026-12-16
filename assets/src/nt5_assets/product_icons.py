"""The colored icons of the workbench.

`ICONS` maps the names of VS Code icons to a drawing. Several names can share one drawing. A name
that is not here, and not in `glyphs.py`, keeps its default icon.
"""

import math

from .palette import (
    BLACK,
    BLACK_TONE,
    BLUE,
    BLUE_TONE,
    BROWN_TONE,
    DARK_STEEL,
    FACE,
    GOLD,
    GRAY,
    GREEN,
    GREEN_TONE,
    LIME,
    MANILA,
    MAROON,
    NAVY,
    ORANGE_TONE,
    PAPER,
    PURPLE,
    PURPLE_TONE,
    RED,
    RED_TONE,
    SCREEN_TONE,
    SILVER,
    SKY,
    SKY_TONE,
    STEEL,
    TEAL_TONE,
    WHITE,
    YELLOW,
    YELLOW_TONE,
    rgb,
)
from .parts import (
    arc_arrow,
    arrow,
    ball,
    bubble,
    bug,
    disk,
    drum,
    folder,
    folder_open,
    gear,
    lens,
    letters,
    monitor,
    page,
    pencil,
    person,
    play,
    sign,
    sparkle,
    text_lines,
    window,
    word,
    wrench,
)

ICONS = {}


def icon(names):
    """Register a drawing under these names, which are separated by spaces."""

    def register(draw):
        for name in names.split():
            if name in ICONS:
                raise ValueError(f"two drawings for {name}")
            ICONS[name] = draw
        return draw

    return register


# ---- Activity bar ----
@icon("explorer-view-icon files")
def explorer(c):
    page(c, 5, 0, 14, 9, fold=3)
    text_lines(c, 7, 12, (3, 10), 5, color=BLUE)
    folder_open(c, 0, 4, 16, 15)


@icon("search-view-icon search-large search-view")
def search_view(c):
    page(c, 5, 0, 15, 13, fold=3)
    text_lines(c, 7, 13, (3, 11), 5, 7, 9, color=BLUE)
    lens(c, 5.5, 8, 4.5, reach=3.4)


@icon(
    "source-control-view-icon source-control git-branch git-branch-create git-branch-delete "
    "git-branch-compact"
)
def branch(c):
    c.fill(c.line((4, 3), (4, 13), w=1.6), NAVY)
    c.fill(c.line((12, 5), (12, 7.5), (4.5, 10.5), w=1.6), NAVY)
    ball(c, 4, 3, 2.6, GREEN_TONE)
    ball(c, 4, 13, 2.6, BLUE_TONE)
    ball(c, 12, 4, 2.6, YELLOW_TONE)


def branch_with(names, kind):
    """The branch with a sign, for the state of the working tree in the status bar."""

    def draw(c):
        branch(c)
        sign(c, kind, 8.5, 8.5, 7.5)

    icon(names)(draw)


branch_with("git-branch-changes", "change")
branch_with("git-branch-staged-changes", "add")
branch_with("git-branch-conflicts", "cross")
branch_with("git-branch-checkout", "check")


@icon("run-view-icon debug-alt debug-alt-small debug")
def debug_view(c):
    play(c, 1, 1, 13, 13)
    bug(c, 10.5, 11, 2.6, 4)


@icon("extensions-view-icon extensions extensions-large")
def extensions(c):
    c.part(c.rect(1, 2, 8, 9), RED_TONE)
    c.part(c.rect(1, 8, 8, 15), BLUE_TONE)
    c.part(c.rect(7, 8, 14, 15), GREEN_TONE)
    c.part(c.poly((12, 0), (16, 4), (12, 8), (8, 4)), YELLOW_TONE)


@icon("test-view-icon beaker microscope beaker-compact beaker-stop")
def beaker(c):
    shape = c.poly((6, 1), (10, 1), (10, 6), (14.5, 13), (14.5, 15), (1.5, 15), (1.5, 13), (6, 6))
    c.part(shape, SKY_TONE)
    liquid = (shape - c.border(shape)) & c.rect(0, 9, 16, 15)
    c.fill(liquid, GREEN_TONE.base)
    c.fill(liquid & c.rect(0, 9, 16, 10), GREEN_TONE.light)
    c.fill(c.rect(5, 0, 11, 2), BLACK)
    c.fill(c.oval(7, 12, 1), WHITE)


@icon("remote-explorer-view-icon remote-explorer")
def network(c):
    c.fill(c.line((4, 8), (4, 14), (12, 14), w=1.4), BLACK)
    monitor(c, 0, 0, 10, 9)
    monitor(c, 6, 5, 16, 14, screen=TEAL_TONE)


@icon(
    "accounts-view-bar-icon account git-pull-request-assignee person person-follow "
    "person-outline person-filled"
)
def account(c):
    person(c)


@icon("organization organization-filled organization-outline live-share")
def people(c):
    person(c, 11, 1, 2.4, 13, 4.4, GREEN_TONE)
    person(c, 5.5, 2, 2.8, 15, 5.4)


@icon("person-add")
def person_add(c):
    person(c)
    sign(c, "add")


@icon("settings-view-bar-icon settings-gear gear gear-compact")
def settings_gear(c):
    gear(c, 8, 8, 8)


@icon("settings settings-compact preferences-editor-label-icon")
def settings(c):
    window(c)
    for y, x in ((6.5, 9.5), (9, 5.5), (11.5, 8)):
        c.fill(c.rect(3, y, 13, y + 0.5), GRAY)
        c.part(c.rect(x, y - 1, x + 2, y + 1.5), BLUE_TONE)


@icon("chat-view-icon chat-sparkle comment-discussion-sparkle")
def chat(c):
    bubble(c, 0, 4, 14, 12, tone=PAPER, tail=3.5)
    text_lines(c, 3, 11, 6, (8, 9), color=BLUE)
    sparkle(c, 12, 4, 4)


# ---- Panels ----
@icon(
    "terminal-view-icon terminal console repl terminal-powershell terminal-cmd terminal-bash "
    "terminal-linux terminal-tmux terminal-git-bash terminal-debian terminal-ubuntu "
    "terminal-compact"
)
def terminal(c):
    window(c, 0, 1, 16, 15, body=BLACK)
    c.fill(c.line((3, 7), (5, 9), (3, 11), w=1), WHITE)
    c.fill(c.rect(6, 11, 10, 12), WHITE)


@icon("output-view-icon output")
def output(c):
    window(c, 0, 1, 16, 15)
    text_lines(c, 2, 13, (6, 10), 8, (10, 9), (12, 11), color=NAVY)


@icon("debug-console-view-icon debug-console")
def debug_console(c):
    terminal(c)
    bug(c, 11.5, 11.5, 2.2, 3.6)


@icon("markers-view-icon warning alert warning-compact")
def warning(c):
    c.part(c.poly((8, 0), (16, 15), (0, 15)), YELLOW_TONE)
    c.fill(c.rect(7, 5, 9, 10.5), BLACK)
    c.fill(c.rect(7, 11.6, 9, 13.4), BLACK)


@icon("ports-view-icon plug")
def plug(c):
    c.fill(c.line((8, 10), (8, 13), (3, 13), (3, 16), w=1.6), BLACK)
    for x in (5, 9.6):
        c.part(c.rect(x, 0, x + 1.8, 5), YELLOW_TONE, bevel=False)
    c.part(c.rect(3, 4, 13, 8) | c.oval(8, 8, 5, 3.4), STEEL)


@icon("comments-view-icon comment-discussion comment-discussion-quote")
def discussion(c):
    bubble(c, 4, 1, 16, 8, tone=SKY_TONE, tail=3, left=False)
    bubble(c, 0, 5, 12, 12, tail=3.2)
    text_lines(c, 2.5, 9.5, 7, (9, 7), color=BLACK)


# ---- Signs ----
@icon("error stop error-compact")
def error(c):
    c.part(c.oval(8, 8, 7.5), RED_TONE)
    c.fill(c.line((5, 5), (11, 11), w=2) | c.line((11, 5), (5, 11), w=2), WHITE)


@icon("info issue-opened")
def info(c):
    c.part(c.oval(8, 7, 7.5, 6.8) | c.poly((6, 12), (11, 12), (11.5, 16)), PAPER)
    c.fill(c.rect(7, 3, 9, 5), BLUE)
    c.fill(c.rect(7, 6, 9, 11) | c.rect(6, 6, 9, 7) | c.rect(6, 10, 10, 11), BLUE)


@icon("question report-question")
def question(c):
    c.part(c.oval(8, 8, 7.5), BLUE_TONE)
    c.fill(
        c.line((5.8, 5.6), (6.4, 4.4), (9.4, 4.4), (10.2, 5.8), (8.2, 7.6), (8.2, 9), w=1.6),
        WHITE,
    )
    c.fill(c.rect(7.4, 10.6, 9, 12.4), WHITE)


@icon(
    "pass issue-closed pass-filled testing-passed-icon verified-filled verified pass-compact "
    "pass-filled-compact"
)
def passed(c):
    c.part(c.oval(8, 8, 7.5), GREEN_TONE)
    c.fill(c.line((4.6, 8), (7, 10.6), (11.6, 5), w=2), WHITE)


@icon("circle-slash circle-slash-compact debug-breakpoint-unsupported")
def no_entry(c):
    disc = c.oval(8, 8, 7.5)
    c.part(disc, RED_TONE)
    hole = c.oval(8, 8, 4.6)
    c.fill(hole, WHITE)
    c.fill(c.line((4, 4), (12, 12), w=2.4) & disc, RED_TONE.base)


@icon("stop-circle")
def stop_circle(c):
    c.part(c.oval(8, 8, 7.5), RED_TONE)
    c.fill(c.rect(5, 5, 11, 11), WHITE)


@icon("play-circle")
def play_circle(c):
    c.part(c.oval(8, 8, 7.5), GREEN_TONE)
    c.fill(c.poly((6, 4), (12, 8), (6, 12)), WHITE)


@icon("lightbulb light-bulb lightbulb-empty lightbulb-compact")
def lightbulb(c):
    c.part(c.oval(8, 5.5, 5) | c.poly((5, 9), (11, 9), (10, 11.5), (6, 11.5)), YELLOW_TONE)
    c.part(c.rect(6, 11, 10, 15), STEEL)
    c.fill(c.rect(6, 12.4, 10, 13.2), GRAY)


@icon("lightbulb-autofix")
def lightbulb_fix(c):
    lightbulb(c)
    sign(c, "check")


@icon("lightbulb-sparkle lightbulb-sparkle-autofix")
def lightbulb_sparkle(c):
    lightbulb(c)
    sparkle(c, 12.5, 12, 3.5)


@icon("sparkle sparkle-filled sparkle-compact")
def stars(c):
    sparkle(c, 7, 8.5, 7)
    sparkle(c, 13.4, 2.8, 2.6)


@icon("wand")
def wand(c):
    c.part(c.line((2, 14), (10, 6), w=2.6), BLACK_TONE)
    sparkle(c, 11.5, 4.5, 4.5)


@icon(
    "loading loading-compact thinking thinking-compact session-in-progress "
    "session-in-progress-compact tree-item-loading"
)
def hourglass(c):
    shape = c.poly(
        (3, 1),
        (13, 1),
        (13, 3.4),
        (9, 8),
        (13, 12.6),
        (13, 15),
        (3, 15),
        (3, 12.6),
        (7, 8),
        (3, 3.4),
    )
    c.part(shape, SKY_TONE, bevel=False)
    inner = shape - c.border(shape)
    c.fill(c.poly((5, 4.4), (11, 4.4), (8, 8)) & inner, GOLD)
    c.fill(c.poly((8, 10.4), (12, 14), (4, 14)) & inner, GOLD)
    c.fill(c.rect(7.6, 7, 8.4, 12) & inner, GOLD)
    c.part(c.rect(2, 0, 14, 2), BROWN_TONE)
    c.part(c.rect(2, 14, 14, 16), BROWN_TONE)


# ---- Files ----
@icon("file file-text symbol-file go-to-editing-session note")
def file(c):
    page(c)
    text_lines(c, 4, 11, (4, 8), 6, 8, 10, (12, 9))


@icon("new-file file-add watermark-new-file")
def new_file(c):
    page(c, 1, 2, 12, 16)
    sparkle(c)


@icon("new-folder file-directory-create new-collection")
def new_folder(c):
    folder(c, 0, 4, 14, 15)
    sparkle(c)


@icon("folder file-directory symbol-folder folder-compact collection collection-small")
def folder_closed(c):
    folder(c)


@icon("folder-opened folder-active folder-opened-compact")
def folder_opened(c):
    folder_open(c)


@icon("root-folder folder-library project project-compact")
def root_folder(c):
    folder(c, 0, 1, 12, 11)
    c.part(c.rect(7, 8, 16, 15), STEEL)
    c.part(c.rect(8, 9, 15, 13), SCREEN_TONE, bevel=False)


@icon("root-folder-opened")
def root_folder_opened(c):
    folder_open(c, 0, 1, 15, 11)
    c.part(c.rect(7, 8, 16, 15), STEEL)
    c.part(c.rect(8, 9, 15, 13), SCREEN_TONE, bevel=False)


@icon("file-symlink-file")
def file_link(c):
    page(c)
    link_mark(c)


@icon("file-symlink-directory file-submodule")
def folder_link(c):
    folder(c)
    link_mark(c)


def link_mark(c):
    """The arrow of a shortcut."""
    c.part(c.rect(0, 8, 8, 16), PAPER, bevel=False)
    c.fill(c.line((2, 14), (2, 12), (5, 11.4), w=1) | c.poly((4, 9), (7, 11.5), (4, 14)), BLACK)


@icon("file-code")
def file_code(c):
    page(c)
    c.fill(c.line((6, 6), (4, 8.5), (6, 11), w=1), BLUE)
    c.fill(c.line((9, 6), (11, 8.5), (9, 11), w=1), BLUE)


@icon("file-binary")
def file_binary(c):
    page(c)
    letters(c, word("01"), 7.5, 6.4, NAVY, fit=9)
    letters(c, word("10"), 7.5, 11.6, NAVY, fit=9)


@icon("file-media file-media-compact")
def picture(c):
    c.part(c.rect(0, 2, 16, 14), PAPER, bevel=False)
    view = c.rect(2, 4, 14, 12)
    c.fill(view, SKY)
    c.fill(c.poly((2, 12), (6, 6), (10, 12)) & view, GREEN)
    c.fill(c.poly((7, 12), (11, 8), (14, 12)) & view, LIME)
    c.fill(c.oval(11.5, 6, 1.4), YELLOW)


@icon("file-pdf")
def file_pdf(c):
    page(c)
    c.part(c.rect(0, 7, 12, 14), RED_TONE, bevel=False)
    letters(c, word("PDF"), 6, 10.5, WHITE, fit=11)


@icon("file-zip archive package")
def package(c):
    c.part(c.poly((8, 1), (16, 4), (16, 12), (8, 16), (0, 12), (0, 4)), BROWN_TONE)
    c.fill(c.poly((8, 1), (15, 4), (8, 7), (1, 4)), BROWN_TONE.light)
    c.fill(
        c.line((1, 4), (8, 7.4), (15, 4), w=0.8) | c.line((8, 7.4), (8, 15), w=0.8), BROWN_TONE.line
    )
    c.fill(c.poly((3, 2.8), (5, 2), (13, 5.2), (11, 6)), MANILA.light)


@icon("copy notebook-copy")
def copy(c):
    page(c, 0, 0, 10, 11, fold=3)
    text_lines(c, 2, 8, (3, 6), 5, 7)
    page(c, 6, 5, 16, 16, fold=3)
    text_lines(c, 8, 14, (8, 12), 10, 12, color=BLUE)


@icon("clippy")
def clipboard(c):
    c.part(c.rect(1, 2, 13, 15), BROWN_TONE)
    c.part(c.rect(4, 0, 10, 4), STEEL)
    page(c, 5, 6, 15, 16, fold=3)
    text_lines(c, 7, 13, (9, 11), 11, 13, color=BLUE)


@icon("save")
def save(c):
    disk(c)


@icon("save-all")
def save_all(c):
    disk(c, 4, 0, 16, 12)
    disk(c, 0, 4, 12, 16)


@icon("save-as")
def save_as(c):
    disk(c)
    pencil(c, 6, 15, 15, 6, w=3.2)


@icon("edit pencil edit-compact edit-code rename")
def edit(c):
    pencil(c, 1, 15, 14, 2, w=4.4)


@icon("edit-session edit-sparkle new-session")
def edit_session(c):
    page(c, 1, 2, 12, 16)
    text_lines(c, 3, 10, (6, 7), 8, 10)
    pencil(c, 5, 13, 15, 3, w=3.4)


@icon("trash trashcan")
def trash(c):
    c.part(c.poly((2, 5), (14, 5), (12.6, 16), (3.4, 16)), STEEL)
    for x0, x1 in ((5, 5.6), (8, 8), (11, 10.4)):
        c.fill(c.line((x0, 7), (x1, 14), w=0.9), GRAY)
    c.part(c.rect(1, 2, 15, 5), STEEL)
    c.part(c.rect(6, 0, 10, 3), STEEL, bevel=False)


@icon("go-to-file symbol-reference preferences-open-settings")
def go_to_file(c):
    page(c, 5, 0, 16, 14)
    text_lines(c, 7, 14, (4, 11), 6, (8, 14))
    arrow(c, 0, 11, 11, 11, GREEN_TONE, shaft=3, head=5, half=4.5)


@icon("open-preview preview open-editors-view-icon")
def open_preview(c):
    page(c, 3, 0, 14, 14)
    text_lines(c, 5, 12, (4, 9), 6, 8)
    lens(c, 5, 9.5, 4, reach=3)


@icon("go-to-search search-details-go")
def go_to_search(c):
    page(c, 2, 0, 13, 14)
    lens(c, 9.5, 9, 4, reach=3)


# ---- Editing and navigation ----
@icon("search search-save search-compact search-fuzzy")
def search(c):
    lens(c, 6, 6, 5.5, reach=5.6)


@icon("search-stop")
def search_stop(c):
    search(c)
    sign(c, "cross")


@icon("search-sparkle")
def search_sparkle(c):
    search(c)
    sparkle(c, 12.5, 3.5, 3.5)


@icon("zoom-in")
def zoom_in(c):
    search(c)
    c.fill(c.rect(5.2, 3, 6.8, 9) | c.rect(3, 5.2, 9, 6.8), NAVY)


@icon("zoom-out")
def zoom_out(c):
    search(c)
    c.fill(c.rect(3, 5.2, 9, 6.8), NAVY)


@icon("replace")
def replace(c):
    letters(c, word("A"), 3, 4, NAVY)
    letters(c, word("B"), 13, 12, MAROON)
    arrow(c, 4, 7.4, 9.6, 13, shaft=1.8, head=3.4, half=3)


@icon("replace-all")
def replace_all(c):
    letters(c, word("A"), 3, 4, NAVY)
    letters(c, word("A"), 9, 4, NAVY)
    letters(c, word("B"), 13, 12, MAROON)
    arrow(c, 4, 7.4, 9.6, 13, shaft=1.8, head=3.4, half=3)


@icon(
    "refresh refresh-compact sync repo-sync sync-compact debug-restart debug-rerun "
    "extension-restart-required"
)
def refresh(c):
    arc_arrow(c, -70, 80, r=5, tone=GREEN_TONE)
    arc_arrow(c, 110, 260, r=5, tone=GREEN_TONE)


@icon("sync-ignored")
def sync_ignored(c):
    refresh(c)
    sign(c, "cross")


@icon("discard notebook-revert")
def undo(c):
    arc_arrow(c, 130, -80, cx=8.5, cy=9.5, r=5, tone=BLUE_TONE, w=2.8, head=4)


@icon("redo")
def redo(c):
    arc_arrow(c, -130, 80, cx=7.5, cy=9.5, r=5, tone=BLUE_TONE, w=2.8, head=4)


def tree_boxes(c, plus):
    for x, y in ((5, 1), (1, 5)):
        c.part(c.rect(x, y, x + 10, y + 10), PAPER, bevel=False)
    c.fill(c.rect(3, 9, 9, 10.4), BLACK)
    if plus:
        c.fill(c.rect(5.3, 7, 6.7, 13), BLACK)


@icon("collapse-all collapse-all-compact")
def collapse_all(c):
    tree_boxes(c, plus=False)


@icon("expand-all")
def expand_all(c):
    tree_boxes(c, plus=True)


@icon("list-tree symbol-structure symbol-struct")
def list_tree(c):
    c.fill(
        c.line((3.5, 4), (3.5, 13.5), (8, 13.5), w=0.8) | c.line((3.5, 8.5), (8, 8.5), w=0.8), GRAY
    )
    c.part(c.rect(1, 1, 6, 5), YELLOW_TONE)
    c.part(c.rect(7, 6, 12, 10.5), SKY_TONE)
    c.part(c.rect(7, 11.5, 12, 16), SKY_TONE)
    c.fill(c.rect(7, 2.6, 14, 3.6) | c.rect(13, 8, 16, 9) | c.rect(13, 13, 16, 14), BLACK)


@icon("list-flat list-unordered list-selection selection list-ordered tree-filter-on-type-off")
def list_flat(c):
    for y, tone in ((1, YELLOW_TONE), (6, SKY_TONE), (11, GREEN_TONE)):
        c.part(c.rect(1, y, 5, y + 4), tone)
        c.fill(c.rect(6.4, y + 1.5, 15, y + 2.5), BLACK)


@icon("checklist tasklist checklist-compact test-results-icon")
def checklist(c):
    for y, done in ((1, True), (6, True), (11, False)):
        c.part(c.rect(1, y, 6, y + 4.6), PAPER, bevel=False)
        if done:
            c.fill(c.line((2.4, y + 1.8), (3.4, y + 3), (6, y), w=1.1), GREEN)
        c.fill(c.rect(7.4, y + 1.6, 15, y + 2.6), BLACK)


@icon("filter list-filter tree-filter-on-type-on")
def filter_(c):
    c.part(c.poly((1, 2), (15, 2), (10, 8), (10, 15), (6, 13), (6, 8)), YELLOW_TONE)


@icon("filter-filled")
def filter_on(c):
    c.part(c.poly((1, 2), (15, 2), (10, 8), (10, 15), (6, 13), (6, 8)), ORANGE_TONE)


@icon("clear-all")
def clear_all(c):
    text_lines(c, 0, 9, 2, (4, 7), 6, (8, 6), 10)
    c.fill(c.line((8, 7), (14.4, 13.4), w=1.7) | c.line((14.4, 7), (8, 13.4), w=1.7), RED)


@icon("close-all")
def close_all(c):
    window(c, 3, 0, 16, 10)
    window(c, 0, 5, 12, 15)
    sign(c, "cross")


@icon("split-horizontal")
def split_horizontal(c):
    window(c, 0, 1, 16, 15)
    c.part(c.rect(7, 4, 9, 14), STEEL, bevel=False)


@icon("split-vertical")
def split_vertical(c):
    window(c, 0, 1, 16, 15)
    c.part(c.rect(1, 8, 15, 10), STEEL, bevel=False)


@icon("window window-compact window-active empty-window default-view-icon layout-menubar")
def plain_window(c):
    window(c, 0, 1, 16, 15)


@icon("multiple-windows open-in-window share-window")
def windows(c):
    window(c, 4, 0, 16, 10)
    window(c, 0, 5, 12, 16)


@icon("browser ports-open-browser-icon")
def browser(c):
    window(c, 0, 1, 16, 15)
    globe_at(c, 8, 10, 4)


@icon("link-external share")
def link_external(c):
    window(c, 0, 4, 12, 16)
    arrow(c, 6, 10, 15, 1, GREEN_TONE, shaft=3, head=5, half=4)


@icon("screen-full")
def screen_full(c):
    window(c, 0, 0, 16, 16)


@icon("screen-normal")
def screen_normal(c):
    c.part(c.rect(0, 0, 16, 16), BLUE_TONE)
    window(c, 3, 4, 13, 13)


def layout(c, side, shown):
    """The frame of the workbench with one part that is shown or hidden."""
    c.part(c.rect(0, 1, 16, 15), STEEL, bevel=False)
    c.fill(c.rect(1, 2, 15, 4), NAVY)
    c.fill(c.rect(1, 5, 15, 14), WHITE)
    area = {"left": (1, 5, 6, 14), "right": (10, 5, 15, 14), "panel": (1, 10, 15, 14)}[side]
    line = {"left": (6, 4, 7, 14), "right": (9, 4, 10, 14), "panel": (1, 9, 15, 10)}[side]
    c.fill(c.rect(*area), BLUE_TONE.base if shown else FACE)
    c.fill(c.rect(*line), BLACK if shown else GRAY)


for _side, _names in {
    "left": "layout-sidebar-left",
    "right": "layout-sidebar-right",
    "panel": "layout-panel",
}.items():
    icon(f"{_names} {_names}-dock")(lambda c, side=_side: layout(c, side, True))
    icon(f"{_names}-off")(lambda c, side=_side: layout(c, side, False))


@icon("layout editor-layout")
def layout_all(c):
    layout(c, "left", True)
    c.fill(c.rect(7, 9, 15, 10), BLACK)
    c.fill(c.rect(7, 10, 15, 14), TEAL_TONE.base)


# ---- Debugging ----
@icon("debug-start debug-run run play run-compact testing-run-icon notebook-execute")
def run(c):
    play(c)


@icon("run-all testing-run-all-icon run-all-coverage")
def run_all(c):
    play(c, 0, 2, 9, 14)
    play(c, 6, 2, 15, 14)


@icon("run-above")
def run_above(c):
    play(c, 5, 5, 15, 16)
    arrow(c, 3.5, 12, 3.5, 1, shaft=2.4, head=4, half=3.5)


@icon("run-below")
def run_below(c):
    play(c, 5, 0, 15, 11)
    arrow(c, 3.5, 4, 3.5, 15, shaft=2.4, head=4, half=3.5)


@icon("run-errors run-with-deps run-coverage testing-coverage-icon coverage")
def run_check(c):
    play(c, 1, 1, 11, 13)
    sign(c, "check")


@icon("debug-all")
def debug_all(c):
    play(c, 0, 0, 10, 12)
    play(c, 5, 0, 15, 12)
    bug(c, 10.5, 11, 2.6, 4)


@icon("debug-continue debug-continue-small")
def debug_continue(c):
    c.part(c.rect(1, 2, 4, 14), BLUE_TONE)
    play(c, 5, 2, 15, 14)


@icon("debug-reverse-continue")
def debug_reverse_continue(c):
    c.part(c.rect(12, 2, 15, 14), BLUE_TONE)
    c.part(c.poly((11, 2), (1, 8), (11, 14)), GREEN_TONE)


@icon("debug-pause")
def debug_pause(c):
    c.part(c.rect(2, 2, 7, 14), BLUE_TONE)
    c.part(c.rect(9, 2, 14, 14), BLUE_TONE)


@icon("debug-stop primitive-square notebook-stop testing-cancel-icon")
def debug_stop(c):
    c.part(c.rect(2, 2, 14, 14), RED_TONE)


@icon("debug-disconnect debug-disconnect-compact")
def debug_disconnect(c):
    plug(c)
    sign(c, "cross")


@icon("debug-connected debug-connected-compact vm-connect")
def debug_connected(c):
    plug(c)
    sign(c, "check")


@icon("debug-step-over testing-skipped-icon")
def step_over(c):
    arc_arrow(c, -85, 100, cx=7.5, cy=8, r=5, tone=BLUE_TONE, w=2.4, head=3.4)
    c.part(c.oval(7.5, 13, 2.4), YELLOW_TONE)


@icon("debug-step-into")
def step_into(c):
    arrow(c, 8, 0, 8, 10, shaft=3, head=5, half=4.5)
    c.part(c.oval(8, 13, 2.6), YELLOW_TONE)


@icon("debug-step-out")
def step_out(c):
    arrow(c, 8, 10, 8, 0, shaft=3, head=5, half=4.5)
    c.part(c.oval(8, 13, 2.6), YELLOW_TONE)


@icon("debug-step-back")
def step_back(c):
    arc_arrow(c, 85, -100, cx=8.5, cy=8, r=5, tone=BLUE_TONE, w=2.4, head=3.4)
    c.part(c.oval(8.5, 13, 2.4), YELLOW_TONE)


@icon("debug-restart-frame")
def restart_frame(c):
    c.part(c.rect(8, 1, 10, 15), BLUE_TONE, bevel=False)
    c.part(c.poly((8, 2), (1, 8), (8, 14)), GREEN_TONE)


@icon("debug-line-by-line")
def line_by_line(c):
    text_lines(c, 6, 15, 2, 5, 8, 11, 14)
    c.part(c.poly((0, 4), (6, 8.5), (0, 13)), YELLOW_TONE)


@icon("bug callstack-view-session")
def bug_icon(c):
    bug(c)


def breakpoint_icons(suffix, mark):
    """Register one kind of breakpoint in its normal, disabled and unverified state."""

    def draw(c, body, line, ink):
        c.part(c.oval(8, 8, 5.5), body, bevel=body is not PAPER)
        if line is not None:
            c.fill(c.border(c.oval(8, 8, 5.5)), line)
        mark(c, ink)

    icon(f"debug-breakpoint{suffix}")(lambda c: draw(c, RED_TONE, None, WHITE))
    icon(f"debug-breakpoint{suffix}-disabled")(lambda c: draw(c, DARK_STEEL, None, WHITE))
    icon(f"debug-breakpoint{suffix}-unverified")(lambda c: draw(c, PAPER, RED, RED))


breakpoint_icons("", lambda c, ink: None)
breakpoint_icons(
    "-conditional",
    lambda c, ink: c.fill(c.rect(6, 6, 10, 7.2) | c.rect(6, 9, 10, 10.2), ink),
)
breakpoint_icons(
    "-function", lambda c, ink: c.fill(c.poly((8, 5.4), (10.6, 10.4), (5.4, 10.4)), ink)
)
breakpoint_icons("-data", lambda c, ink: c.fill(c.rect(6, 6, 10, 10), ink))
breakpoint_icons("-log", lambda c, ink: c.fill(c.poly((8, 5), (11, 8), (8, 11), (5, 8)), ink))


@icon("debug-breakpoint-pending")
def breakpoint_pending(c):
    c.part(c.oval(8, 8, 5.5), PAPER, bevel=False)
    c.fill(c.border(c.oval(8, 8, 5.5)), GRAY)


@icon("debug-hint")
def breakpoint_hint(c):
    disc = c.oval(8, 8, 5.5)
    c.fill(disc, rgb("f4a8a0"))
    c.fill(c.border(disc), rgb("c86860"))


@icon("debug-stackframe")
def stack_frame(c):
    arrow(c, 2, 8, 14, 8, YELLOW_TONE, shaft=4, head=6, half=5.5)


@icon("debug-stackframe-focused debug-stackframe-active")
def stack_frame_focused(c):
    arrow(c, 2, 8, 14, 8, GREEN_TONE, shaft=4, head=6, half=5.5)


@icon("activate-breakpoints breakpoints-activate")
def activate_breakpoints(c):
    c.part(c.oval(6, 6, 5.5), RED_TONE)
    c.part(c.oval(10, 10, 5.5), PAPER, bevel=False)
    c.fill(c.border(c.oval(10, 10, 5.5)), RED)


@icon("debug-coverage testing-coverage testing-debug-all-icon")
def coverage(c):
    bug(c, 6.5, 7.5, 3.4, 4.8)
    sign(c, "check")


# ---- Source control ----
@icon("git-commit")
def commit(c):
    c.fill(c.line((8, 0.5), (8, 15.5), w=1.6), NAVY)
    ball(c, 8, 8, 4, YELLOW_TONE)


@icon("git-merge merge merge-into")
def merge(c):
    c.fill(c.line((4, 3), (4, 13), w=1.6) | c.line((4, 4), (8, 8.5), (12, 9), w=1.6), NAVY)
    ball(c, 4, 3, 2.6, GREEN_TONE)
    ball(c, 4, 13, 2.6, BLUE_TONE)
    ball(c, 12, 9, 2.6, YELLOW_TONE)


@icon(
    "git-pull-request git-pull-request-abandoned git-pull-request-create "
    "git-pull-request-draft git-pull-request-go-to-changes git-pull-request-done"
)
def pull_request(c):
    c.fill(c.line((3.4, 3), (3.4, 13), w=1.6), NAVY)
    c.fill(c.line((12.6, 13), (12.6, 4.4), (9, 4.4), w=1.6), NAVY)
    c.fill(c.poly((9.6, 1), (9.6, 7.8), (6, 4.4)), NAVY)
    ball(c, 3.4, 3, 2.6, GREEN_TONE)
    ball(c, 3.4, 13, 2.6, BLUE_TONE)
    ball(c, 12.6, 13, 2.6, YELLOW_TONE)


@icon("git-compare compare-changes compare diff diff-sidebyside diff-multiple diff-single")
def compare(c):
    page(c, 0, 1, 8, 15, fold=2)
    page(c, 8, 1, 16, 15, fold=2)
    c.fill(c.rect(2, 4, 5, 5) | c.rect(2, 12, 6, 13), GRAY)
    c.fill(c.rect(10, 4, 13, 5) | c.rect(10, 12, 14, 13), GRAY)
    c.fill(c.rect(1, 6.5, 7, 10), rgb("ffb0a8"))
    c.fill(c.rect(9, 6.5, 15, 10), rgb("a8e8a0"))


@icon("repo repo-delete repo-compact repo-selected repo-clone repo-pinned repo-create")
def repo(c):
    c.part(c.poly((2, 2), (4, 0), (14, 0), (14, 14), (12, 16), (2, 16)), TEAL_TONE)
    c.fill(c.rect(3, 12.6, 12, 15), WHITE)
    c.fill(c.rect(3, 13.6, 12, 14.2), GRAY)
    c.fill(c.rect(4.4, 1, 5.4, 12), TEAL_TONE.dark)
    c.part(c.rect(7, 3, 12, 6.4), PAPER, bevel=False)


@icon("gist-fork repo-forked repo-forked-compact")
def fork(c):
    c.fill(c.line((3.4, 3), (3.4, 7), (8, 8.6), (12.6, 7), (12.6, 3), w=1.6), NAVY)
    c.fill(c.line((8, 8), (8, 13), w=1.6), NAVY)
    ball(c, 3.4, 3, 2.6, GREEN_TONE)
    ball(c, 12.6, 3, 2.6, YELLOW_TONE)
    ball(c, 8, 13, 2.6, BLUE_TONE)


@icon("repo-push git-stash-apply export")
def push(c):
    drum(c, 2, 7, 14, 16, STEEL)
    arrow(c, 8, 9, 8, 0, GREEN_TONE, shaft=3, head=4.6, half=4.4)


@icon("repo-pull repo-fetch git-fetch git-stash-pop insert")
def pull(c):
    drum(c, 2, 7, 14, 16, STEEL)
    arrow(c, 8, 0, 8, 9.6, BLUE_TONE, shaft=3, head=4.6, half=4.4)


@icon("git-stash inbox")
def stash(c):
    c.part(c.poly((1, 9), (3, 3), (13, 3), (15, 9), (15, 15), (1, 15)), STEEL)
    page(c, 4, 0, 12, 10, fold=3)
    c.part(c.rect(1, 9, 15, 15), STEEL)
    c.fill(c.rect(5, 11, 11, 12.4), BLACK)


def change_icon(names, tone, mark):
    def draw(c):
        c.part(c.rect(2, 2, 14, 14), tone)
        mark(c)

    icon(names)(draw)


change_icon(
    "diff-added",
    GREEN_TONE,
    lambda c: c.fill(c.rect(7, 4, 9, 12) | c.rect(4, 7, 12, 9), WHITE),
)
change_icon("diff-removed", RED_TONE, lambda c: c.fill(c.rect(4, 7, 12, 9), WHITE))
change_icon("diff-modified", BLUE_TONE, lambda c: c.fill(c.oval(8, 8, 3), WHITE))
change_icon(
    "diff-renamed",
    PURPLE_TONE,
    lambda c: c.fill(c.rect(4, 7, 8, 9) | c.poly((8, 4), (12, 8), (8, 12)), WHITE),
)
change_icon("diff-ignored", STEEL, lambda c: c.fill(c.line((5, 11), (11, 5), w=1.6), BLACK))


# ---- Common objects ----
def globe_at(c, cx, cy, r):
    disc = c.oval(cx, cy, r)
    c.part(disc, BLUE_TONE)
    inner = disc - c.border(disc)
    land = c.poly(
        (cx - r * 0.7, cy - r * 0.6),
        (cx - r * 0.1, cy - r * 0.8),
        (cx + r * 0.1, cy - r * 0.2),
        (cx - r * 0.3, cy + r * 0.1),
        (cx - r * 0.2, cy + r * 0.7),
        (cx - r * 0.7, cy + r * 0.1),
    ) | c.poly(
        (cx + r * 0.3, cy - r * 0.5),
        (cx + r * 0.8, cy - r * 0.3),
        (cx + r * 0.8, cy + r * 0.4),
        (cx + r * 0.4, cy + r * 0.6),
        (cx + r * 0.2, cy),
    )
    c.fill(land & inner, LIME)


@icon("globe ports-forward")
def globe(c):
    globe_at(c, 8, 8, 8)


@icon("remote remote-compact")
def remote(c):
    c.fill(c.poly((1, 4), (3, 2), (8.4, 7.4), (3, 12.8), (1, 10.8), (4.6, 7.4)), BLACK)
    c.fill(c.poly((15, 5.4), (13, 3.4), (7.6, 8.8), (13, 14.2), (15, 12.2), (11.4, 8.8)), BLACK)


@icon(
    "server server-process server-environment mcp mcp-compact notebook-kernel-select "
    "process-explorer-editor-label-icon"
)
def server(c):
    c.part(c.rect(3, 0, 13, 16), STEEL)
    c.part(c.rect(5, 2, 11, 5), PAPER, bevel=False)
    c.fill(c.rect(6, 3, 10, 4), GRAY)
    c.part(c.rect(5, 6, 11, 8), PAPER, bevel=False)
    c.fill(c.rect(5, 10, 7, 11.4), LIME)
    for y in (12.4, 14):
        c.fill(c.rect(5, y, 11, y + 0.7), GRAY)


@icon("database")
def database(c):
    drum(c, 2, 0, 14, 16, YELLOW_TONE)
    c.fill(c.rect(3, 6.4, 13, 7.2) | c.rect(3, 10.4, 13, 11.2), YELLOW_TONE.line)


@icon("vm device-desktop vm-active vm-running vm-outline vm-small vm-compact device-camera-video")
def computer(c):
    monitor(c, 0, 0, 16, 15)


@icon("device-mobile")
def mobile(c):
    c.part(c.round_rect(4, 0, 12, 16), BLACK_TONE)
    c.part(c.rect(5, 2, 11, 12), SCREEN_TONE)
    c.fill(c.rect(7, 13, 9, 14.4), SILVER)


@icon("device-camera screen-cut")
def camera(c):
    c.part(c.rect(1, 4, 15, 14) | c.rect(5, 2, 11, 5), DARK_STEEL)
    c.part(c.oval(8, 9, 4), BLACK_TONE)
    c.fill(c.oval(8, 9, 2), BLUE_TONE.base)
    c.fill(c.rect(12, 5, 14, 6.4), YELLOW)


@icon("history clock clockface watch timeline-view-icon timeline-open watermark-open-recent")
def clock(c):
    c.part(c.oval(8, 8, 7.5), PAPER)
    for x, y in ((8, 2.4), (8, 13.6), (2.4, 8), (13.6, 8)):
        c.fill(c.rect(x - 0.5, y - 0.5, x + 0.5, y + 0.5), GRAY)
    c.fill(c.line((8, 3.6), (8, 8), w=1.2) | c.line((8, 8), (11, 9.6), w=1.2), NAVY)


@icon("calendar")
def calendar(c):
    c.part(c.rect(1, 2, 15, 15), PAPER)
    c.fill(c.rect(2, 3, 14, 6), RED_TONE.base)
    for y in (8, 10.4, 12.8):
        for x in (3, 6, 9, 12):
            c.fill(c.rect(x, y, x + 1.4, y + 1.2), NAVY)
    for x in (4, 11):
        c.part(c.rect(x, 0, x + 1.6, 4), STEEL, bevel=False)


def eye_shape(c):
    shape = c.poly((0, 8), (4, 4), (8, 2.6), (12, 4), (16, 8), (12, 12), (8, 13.4), (4, 12))
    c.part(shape, PAPER, bevel=False)
    c.fill(c.border(shape), BLACK)
    c.part(c.oval(8, 8, 3.6), BLUE_TONE)
    c.fill(c.oval(8, 8, 1.4), BLACK)


@icon("eye eye-unwatch eye-watch")
def eye(c):
    eye_shape(c)


@icon("eye-closed testing-hidden")
def eye_closed(c):
    eye_shape(c)
    c.fill(c.line((2, 14), (14, 2), w=2), RED)


@icon("lock lock-small gist-private git-fork-private mirror-private extensions-private")
def lock(c):
    c.part(c.ring(c.oval(8, 5.5, 5, 5.5), 2) & c.rect(0, 0, 16, 8), DARK_STEEL)
    c.part(c.rect(2, 7, 14, 16), YELLOW_TONE)
    c.fill(c.oval(8, 10.6, 1.4) | c.rect(7.4, 11, 8.6, 14), BLACK)


@icon("unlock")
def unlock(c):
    c.part(c.ring(c.oval(11, 5.5, 5, 5.5), 2) & c.rect(5, 0, 16, 6.6), DARK_STEEL)
    c.part(c.rect(0, 7, 12, 16), YELLOW_TONE)
    c.fill(c.oval(6, 10.6, 1.4) | c.rect(5.4, 11, 6.6, 14), BLACK)


@icon("key")
def key(c):
    c.part(
        c.line((6, 10), (14.5, 1.5), w=2.2)
        | c.line((11, 5), (13.4, 7.4), w=2)
        | c.line((13.4, 2.6), (15, 4.4), w=2)
        | c.oval(4.6, 11.4, 4.2),
        YELLOW_TONE,
    )
    c.fill(c.oval(4, 12, 1.3), BLACK)


@icon("shield workspace-trust-banner shield-compact workspace-trusted extension-workspace-trust")
def shield(c):
    shape = c.poly((8, 0), (15, 2), (15, 8), (8, 16), (1, 8), (1, 2))
    c.part(shape, STEEL)
    inner = shape - c.border(shape)
    for x0, y0, x1, y1, color in (
        (2, 1, 8, 7.6, RED_TONE.base),
        (8, 1, 14, 7.6, GREEN_TONE.base),
        (2, 7.6, 8, 15, BLUE_TONE.base),
        (8, 7.6, 14, 15, YELLOW_TONE.base),
    ):
        c.fill(c.rect(x0, y0, x1, y1) & inner, color)
    c.fill(inner & (c.grow(c.border(shape)) - c.border(shape)), STEEL.light)


@icon("workspace-untrusted workspace-unknown workspace-unspecified")
def shield_unknown(c):
    c.part(c.poly((8, 0), (15, 2), (15, 8), (8, 16), (1, 8), (1, 2)), YELLOW_TONE)
    c.fill(c.rect(7, 3, 9, 9) | c.rect(7, 10.4, 9, 12.2), BLACK)


@icon("bell notifications-configure-bell")
def bell(c):
    c.part(c.oval(8, 13.6, 2), BROWN_TONE)
    c.part(
        c.oval(8, 5.6, 4.6, 5)
        | c.poly((3.4, 5), (12.6, 5), (13.4, 10), (15.4, 13), (0.6, 13), (2.6, 10)),
        YELLOW_TONE,
    )


@icon("bell-dot bell-slash-dot")
def bell_dot(c):
    bell(c)
    ball(c, 12.6, 3.4, 3.2, RED_TONE)


@icon("bell-slash notifications-do-not-disturb")
def bell_slash(c):
    bell(c)
    c.fill(c.line((2, 14.4), (14.4, 2), w=2), RED)


@icon("home")
def home(c):
    c.part(c.rect(11, 2, 13, 7), BROWN_TONE, bevel=False)
    c.part(c.rect(3, 7, 13, 15), PAPER)
    c.part(c.rect(7, 10, 10, 15), BROWN_TONE, bevel=False)
    c.part(c.poly((8, 0.6), (16, 9), (0, 9)), RED_TONE)


def star_shape(c, cx=8, cy=8.6, r=8):
    points = []
    for i in range(10):
        d = r if i % 2 == 0 else r * 0.44
        points.append((cx + d * math.sin(math.pi * i / 5), cy - d * math.cos(math.pi * i / 5)))
    return c.poly(*points)


@icon("star-full star-delete extensions-star-full")
def star_full(c):
    c.part(star_shape(c), YELLOW_TONE)


@icon("star star-add star-empty extensions-star-empty extensions-rating")
def star_empty(c):
    c.part(star_shape(c), PAPER)


@icon("star-half extensions-star-half")
def star_half(c):
    c.part(star_shape(c), PAPER)
    half = star_shape(c) & c.rect(0, 0, 8, 16)
    c.part(half, YELLOW_TONE)


def heart_shape(c):
    return (
        c.oval(4.6, 5.4, 4.1)
        | c.oval(11.4, 5.4, 4.1)
        | c.poly((0.9, 7), (15.1, 7), (8, 15))
        | c.rect(4, 5, 12, 7.4)
    )


@icon("heart")
def heart(c):
    c.part(heart_shape(c), PAPER)


@icon("heart-filled extensions-sponsor")
def heart_filled(c):
    c.part(heart_shape(c), RED_TONE)


@icon("bookmark")
def bookmark(c):
    c.part(c.poly((3, 0), (13, 0), (13, 16), (8, 11), (3, 16)), RED_TONE)


@icon("book library library-compact book-compact")
def book(c):
    for side, x0, x1 in ((0, 0, 8), (1, 8, 16)):
        c.part(c.rect(x0, 2, x1, 15), BLUE_TONE)
        c.part(c.rect(x0 + (1 if side == 0 else 0), 1, x1 - (0 if side == 0 else 1), 13), PAPER)
    text_lines(c, 2.4, 6.6, 4, 6, 8, (10, 5))
    text_lines(c, 9.4, 13.6, 4, 6, (8, 12), 10)


@icon("notebook notebook-template")
def notebook(c):
    c.part(c.rect(3, 0, 15, 16), BLUE_TONE)
    c.part(c.rect(6, 3, 13, 7), PAPER, bevel=False)
    for y in (2, 5, 8, 11, 13.6):
        c.part(c.rect(1, y, 5, y + 1.4), STEEL, bevel=False)


@icon("tag git-pull-request-label tag-add tag-remove ports-label-icon")
def tag(c):
    c.part(c.poly((1, 1), (8, 1), (16, 9), (9, 16), (1, 8)), YELLOW_TONE)
    c.fill(c.oval(4.6, 4.6, 1.4), BLACK)


@icon("pin timeline-pin")
def pin(c):
    c.fill(c.line((6, 10), (1, 15), w=1), BLACK)
    c.part(c.poly((4, 6), (10, 12), (11.4, 10), (14.4, 7), (9, 1.6), (6, 4.6)), STEEL)
    c.part(c.poly((8, 1), (10, 0), (16, 6), (15, 8)), STEEL)


@icon("pinned unpin timeline-unpin pinned-dirty")
def pinned(c):
    c.fill(c.line((8, 10), (8, 16), w=1), BLACK)
    c.part(c.rect(5, 2, 11, 9), RED_TONE)
    c.part(c.rect(3, 8, 13, 11), RED_TONE)
    c.part(c.rect(4, 0, 12, 3), RED_TONE)


@icon("mail mail-read")
def mail(c):
    c.part(c.rect(0, 3, 16, 14), PAPER)
    c.fill(c.line((1, 4), (8, 10), (15, 4), w=1), BLACK)
    c.fill(c.line((1, 13), (6, 8.6), w=0.7) | c.line((15, 13), (10, 8.6), w=0.7), GRAY)


@icon(
    "comment comment-add comment-compact comment-draft review-comment-thread ask ask-compact "
    "feedback survey"
)
def comment(c):
    bubble(c)
    text_lines(c, 4, 12, 4.4, (6.8, 10), color=BLACK)


@icon("comment-unresolved comment-unresolved-compact")
def comment_unresolved(c):
    bubble(c)
    ball(c, 8, 6.5, 2.6, BLUE_TONE)


@icon("report megaphone issue-reporter")
def report(c):
    bubble(c, tone=PAPER)
    c.fill(c.rect(7, 3.4, 9, 7) | c.rect(7, 8, 9, 9.6), RED)


@icon("cloud cloud-small cloud-compact azure")
def cloud(c):
    c.part(cloud_shape(c), SKY_TONE)


def cloud_shape(c, dy=0.0):
    return (
        c.oval(5, 9 + dy, 4.6, 3.6)
        | c.oval(8.4, 6.6 + dy, 4.6)
        | c.oval(12, 9.2 + dy, 4, 3.4)
        | c.rect(4, 8 + dy, 12.6, 12.6 + dy)
    )


@icon(
    "cloud-download cloud-download-compact download desktop-download clone extensions-install-count"
)
def cloud_download(c):
    c.part(cloud_shape(c, -2), SKY_TONE)
    arrow(c, 8, 6, 8, 16, BLUE_TONE, shaft=3, head=4.6, half=4.4)


@icon("cloud-upload cloud-upload-compact")
def cloud_upload(c):
    c.part(cloud_shape(c, -2), SKY_TONE)
    arrow(c, 8, 16, 8, 6, GREEN_TONE, shaft=3, head=4.6, half=4.4)


@icon("zap symbol-event")
def zap(c):
    c.part(c.poly((9, 0), (3, 9), (7, 9), (5, 16), (13, 6.4), (9, 6.4), (12, 0)), YELLOW_TONE)


@icon("flame rocket rocket-compact")
def flame(c):
    c.part(
        c.poly((8, 0), (10, 4), (12, 3), (14, 9), (12.4, 14), (8, 16), (3.6, 14), (2, 9), (5, 6)),
        ORANGE_TONE,
    )
    c.fill(c.poly((8, 7), (10.6, 11), (8, 14.4), (5.4, 11)), YELLOW)


@icon("tools tools-compact wrench wrench-subaction symbol-property")
def tools(c):
    wrench(c)


@icon("symbol-color symbol-customcolor symbol-color-compact paintcan color-mode")
def palette(c):
    shape = c.oval(8, 8, 8, 6.4) - c.oval(12.4, 12.6, 2.6, 2)
    c.part(shape, MANILA)
    for x, y, color in (
        (4, 8, RED),
        (6, 4.6, YELLOW),
        (10, 4.4, LIME),
        (12.6, 7.4, BLUE),
        (6.6, 11.4, PURPLE),
    ):
        c.fill(c.oval(x, y, 1.4), color)


@icon(
    "keyboard record-keys record-keys-compact keybindings-editor-label-icon keybindings-record-keys"
)
def keyboard(c):
    c.part(c.rect(0, 4, 16, 13), STEEL)
    for y in (6, 8):
        for x in (2, 4, 6, 8, 10, 12):
            c.fill(c.rect(x, y, x + 1.3, y + 1.3), GRAY)
    c.fill(c.rect(4, 10, 12, 11.3), GRAY)


@icon("graph dashboard")
def graph(c):
    c.part(c.rect(0, 1, 16, 15), PAPER, bevel=False)
    for x, y, tone in ((2, 8, RED_TONE), (6, 4, BLUE_TONE), (10, 6, GREEN_TONE)):
        c.part(c.rect(x, y, x + 4, 13.4), tone)


@icon("graph-line pulse graph-scatter")
def graph_line(c):
    c.part(c.rect(0, 1, 16, 15), BLACK_TONE, bevel=False)
    c.fill(c.line((2, 9), (5, 9), (7, 4), (9, 12), (11, 8), (14, 8), w=1), rgb("40ff40"))


@icon("pie-chart")
def pie_chart(c):
    disc = c.oval(8, 8, 7.5)
    c.part(disc, BLUE_TONE)
    slice_ = disc & c.poly((8, 8), (8, 0), (16, 0), (16, 11))
    c.part(slice_, YELLOW_TONE)


@icon("table")
def table(c):
    c.part(c.rect(0, 1, 16, 15), PAPER, bevel=False)
    c.fill(c.rect(1, 2, 15, 5), SKY)
    c.fill(c.rect(1, 5, 15, 6) | c.rect(1, 9.4, 15, 10.2), GRAY)
    c.fill(c.rect(5, 2, 6, 14) | c.rect(10, 2, 11, 14), GRAY)


@icon("law")
def law(c):
    c.fill(c.rect(7.4, 1, 8.6, 14) | c.rect(2, 3, 14, 4.2), BLACK)
    c.part(c.rect(4, 13, 12, 16), BROWN_TONE)
    for x in (3.4, 12.6):
        c.fill(c.line((x, 4), (x - 2.4, 9), w=0.7) | c.line((x, 4), (x + 2.4, 9), w=0.7), GRAY)
        c.part(
            c.poly((x - 3.2, 8.6), (x + 3.2, 8.6), (x + 1.6, 11.4), (x - 1.6, 11.4)), YELLOW_TONE
        )


@icon("target")
def target(c):
    c.part(c.oval(8, 8, 8), RED_TONE, bevel=False)
    c.fill(c.oval(8, 8, 5.4), WHITE)
    c.fill(c.oval(8, 8, 3), RED)


@icon("mic mic-filled mic-compact voice-mode voice-mode-compact unmute")
def mic(c):
    c.fill(c.ring(c.oval(8, 7, 5.6, 5.6), 1.2) & c.rect(0, 7, 16, 14), BLACK)
    c.fill(c.rect(7.4, 12, 8.6, 15) | c.rect(4, 14.4, 12, 15.6), BLACK)
    c.part(c.oval(8, 3.4, 3) | c.rect(5, 3, 11, 8) | c.oval(8, 8, 3), STEEL)


@icon("send")
def send(c):
    c.part(c.poly((0, 1), (16, 8), (0, 15), (2.4, 8)), BLUE_TONE)
    c.fill(c.rect(2.4, 7.5, 9, 8.5), WHITE)


@icon("robot hubot agent agent-compact copilot copilot-compact copilot-large")
def robot(c):
    c.fill(c.rect(7.4, 0, 8.6, 4), BLACK)
    c.fill(c.oval(8, 1, 1.4), RED)
    c.part(c.round_rect(2, 3, 14, 12), STEEL)
    c.fill(c.rect(4, 5.4, 7, 8) | c.rect(9, 5.4, 12, 8), NAVY)
    c.fill(c.rect(5, 6, 6, 7) | c.rect(10, 6, 11, 7), rgb("60ffff"))
    c.fill(c.rect(5, 9.4, 11, 10.4), BLACK)
    c.part(c.rect(4, 11, 12, 16), DARK_STEEL)


@icon("github mark-github logo-github github-inverted github-alt octoface")
def octocat(c):
    c.part(
        c.oval(8, 9, 7, 6.4)
        | c.poly((1.6, 1), (6, 4), (2, 9))
        | c.poly((14.4, 1), (10, 4), (14, 9)),
        BLACK_TONE,
    )
    c.fill(c.oval(8, 10.4, 5, 3.4), rgb("fcd0a0"))
    c.fill(c.oval(5.6, 10, 1.1, 1.6) | c.oval(10.4, 10, 1.1, 1.6), BLACK)


@icon("inspect developer-tools")
def inspect(c):
    window(c, 0, 1, 14, 13)
    c.part(
        c.poly((6, 5), (15, 11.4), (11, 12), (13, 16), (11, 16), (9, 12.6), (6, 15)),
        PAPER,
        bevel=False,
    )


@icon(
    "map map-horizontal fold-horizontal map-filled map-horizontal-filled "
    "fold-horizontal-filled compass compass-active compass-dot"
)
def map_(c):
    c.part(c.oval(8, 8, 8), STEEL)
    c.part(c.oval(8, 8, 5.8), PAPER, bevel=False)
    c.fill(c.poly((11.4, 4.6), (9.2, 9.2), (6.8, 6.8)), RED)
    c.fill(c.poly((4.6, 11.4), (9.2, 9.2), (6.8, 6.8)), NAVY)


@icon("circuit-board chip")
def chip(c):
    for v in (4, 7.4, 10.8):
        c.fill(c.rect(v, 0, v + 1.2, 16) | c.rect(0, v, 16, v + 1.2), GOLD)
    c.part(c.rect(2, 2, 14, 14), BLACK_TONE)
    c.fill(c.rect(4.4, 4.4, 6, 6), SILVER)


@icon("layers layers-active layers-dot versions extensions-pre-release")
def layers(c):
    for y, tone in ((10.6, BLUE_TONE), (7.6, GREEN_TONE), (4.6, YELLOW_TONE)):
        c.part(c.poly((8, y - 4.6), (16, y), (8, y + 4.6), (0, y)), tone)


# ---- Symbols of a program, as in the class view of Visual Studio ----
def brick(c, cx, cy, w, h, depth, tone):
    """A small block seen from above and from the side."""
    front = c.poly(
        (cx - w, cy), (cx, cy + h * 0.6), (cx, cy + h * 0.6 + depth), (cx - w, cy + depth)
    )
    side = c.poly(
        (cx, cy + h * 0.6), (cx + w, cy), (cx + w, cy + depth), (cx, cy + h * 0.6 + depth)
    )
    top = c.poly((cx, cy - h * 0.6), (cx + w, cy), (cx, cy + h * 0.6), (cx - w, cy))
    whole = front | side | top
    c.fill(c.grow(whole), tone.line)
    c.fill(front, tone.base)
    c.fill(side, tone.dark)
    c.fill(top, tone.light)


@icon("symbol-method symbol-function symbol-constructor symbol-method-arrow terminal-symbol-method")
def symbol_method(c):
    brick(c, 9.4, 5.6, 5, 5, 5, PURPLE_TONE)
    c.fill(c.rect(0, 5, 3, 6) | c.rect(0, 8, 3, 9) | c.rect(1, 11, 4, 12), BLACK)


@icon("symbol-field")
def symbol_field(c):
    brick(c, 8, 6.4, 6, 5, 4, TEAL_TONE)


@icon("variable symbol-variable terminal-symbol-argument")
def symbol_variable(c):
    c.fill(c.line((4, 2.5), (1.6, 2.5), (1.6, 13.5), (4, 13.5), w=1.2), BLACK)
    c.fill(c.line((12, 2.5), (14.4, 2.5), (14.4, 13.5), (12, 13.5), w=1.2), BLACK)
    brick(c, 8, 6.8, 3.6, 3.6, 3, BLUE_TONE)


@icon("variable-group")
def symbol_variables(c):
    brick(c, 10.6, 4, 4, 3.6, 3, TEAL_TONE)
    brick(c, 5.4, 9, 4, 3.6, 3, BLUE_TONE)


@icon("symbol-class outline-view-icon")
def symbol_class(c):
    c.fill(c.line((5, 6), (11.6, 4), w=1) | c.line((5, 7), (11.6, 12), w=1), BLACK)
    brick(c, 4.6, 5.4, 4, 4, 3.4, YELLOW_TONE)
    brick(c, 12, 3.6, 2.8, 2.8, 2, TEAL_TONE)
    brick(c, 12, 11, 2.8, 2.8, 2, PURPLE_TONE)


@icon("symbol-interface")
def symbol_interface(c):
    c.fill(c.rect(5, 7.4, 12, 8.6), BLACK)
    ball(c, 4, 8, 3.6, PURPLE_TONE)
    c.fill(c.ring(c.oval(12.4, 8, 3.2), 1.2), BLACK)


@icon("symbol-module symbol-package symbol-namespace symbol-object terminal-symbol-module")
def symbol_module(c):
    c.fill(
        c.line((6, 1.8), (3.6, 2.6), (3.6, 7), (1.4, 8), (3.6, 9), (3.6, 13.4), (6, 14.2), w=1.6),
        NAVY,
    )
    c.fill(
        c.line(
            (10, 1.8), (12.4, 2.6), (12.4, 7), (14.6, 8), (12.4, 9), (12.4, 13.4), (10, 14.2), w=1.6
        ),
        NAVY,
    )


@icon("json bracket bracket-dot bracket-error")
def json_(c):
    symbol_module(c)
    c.fill(c.rect(7, 9.6, 9, 11.4) | c.rect(7, 5, 9, 6.8), RED)


@icon("symbol-enum symbol-value terminal-symbol-option")
def symbol_enum(c):
    page(c, 1, 1, 15, 15, fold=0.01)
    for y, color in ((3, RED), (7, GREEN), (11, BLUE)):
        c.fill(c.rect(3, y, 5.4, y + 2), color)
        c.fill(c.rect(7, y + 0.5, 13, y + 1.5), BLACK)


@icon("symbol-enum-member terminal-symbol-option-value")
def symbol_enum_member(c):
    page(c, 1, 4, 15, 12, fold=0.01)
    c.fill(c.rect(3, 6.6, 6, 9.4), BLUE)
    c.fill(c.rect(7.4, 7.4, 13, 8.6), BLACK)


@icon("symbol-constant")
def symbol_constant(c):
    brick(c, 8, 6.4, 6, 5, 4, STEEL)
    c.fill(c.rect(5, 8, 11, 9) | c.rect(5, 10, 11, 11), NAVY)


@icon("symbol-keyword")
def symbol_keyword(c):
    page(c, 0, 3, 16, 13, fold=0.01)
    letters(c, word("KEY"), 8, 8, BLUE, fit=14)


@icon("symbol-snippet")
def symbol_snippet(c):
    page(c, 1, 1, 15, 15, fold=0.01)
    text_lines(c, 3, 13, 3, (5, 10), color=BLUE)
    text_lines(c, 3, 13, (11, 9), color=GRAY)
    c.fill(c.rect(3, 7, 13, 9), YELLOW)


@icon("symbol-operator symbol-ruler symbol-unit")
def symbol_operator(c):
    c.part(c.rect(1, 1, 15, 15), SKY_TONE)
    c.fill(c.rect(3, 5, 7.4, 6) | c.rect(4.7, 3.2, 5.7, 7.8), NAVY)
    c.fill(c.rect(9, 5, 13, 6), NAVY)
    c.fill(c.line((3.6, 9.6), (6.8, 12.8), w=1) | c.line((6.8, 9.6), (3.6, 12.8), w=1), NAVY)
    c.fill(c.rect(9, 10, 13, 11) | c.rect(9, 12, 13, 13), NAVY)


@icon("symbol-string")
def symbol_string(c):
    page(c, 0, 3, 16, 13, fold=0.01)
    letters(c, ["# #", "# #", "   ", "   "], 3.6, 8, RED)
    letters(c, ["# #", "# #", "   ", "   "], 12.4, 8, RED)
    letters(c, [" # ", "# #", " # "], 8, 9, BLACK)


@icon("symbol-key symbol-text")
def symbol_text(c):
    page(c, 0, 3, 16, 13, fold=0.01)
    letters(c, word("ABC"), 8, 8, BLACK, fit=14)


@icon("symbol-numeric symbol-number")
def symbol_number(c):
    c.part(c.rect(0, 2, 16, 14), SKY_TONE)
    letters(c, word("123"), 8, 8, NAVY, fit=14)


@icon("symbol-boolean symbol-null")
def symbol_boolean(c):
    c.part(c.rect(0, 3, 8, 13), GREEN_TONE)
    c.part(c.rect(8, 3, 16, 13), RED_TONE)
    c.fill(c.line((2.4, 8), (3.6, 9.6), (6, 6), w=1.2), WHITE)
    c.fill(c.line((10.4, 6.4), (13.6, 9.6), w=1.2) | c.line((13.6, 6.4), (10.4, 9.6), w=1.2), WHITE)


@icon("array symbol-array")
def symbol_array(c):
    c.fill(c.line((5, 1.6), (2, 1.6), (2, 14.4), (5, 14.4), w=1.4), BLACK)
    c.fill(c.line((11, 1.6), (14, 1.6), (14, 14.4), (11, 14.4), w=1.4), BLACK)
    for y, tone in ((3.4, RED_TONE), (6.6, GREEN_TONE), (9.8, BLUE_TONE)):
        c.part(c.rect(6, y, 10, y + 3), tone, bevel=False)


@icon("symbol-parameter symbol-type-parameter")
def symbol_parameter(c):
    c.fill(
        c.line((5, 2), (1.6, 8), (5, 14), w=1.4) | c.line((11, 2), (14.4, 8), (11, 14), w=1.4),
        BLACK,
    )
    c.fill(c.rect(5.4, 5, 10.6, 6.6) | c.rect(7.2, 5, 8.8, 11.6), NAVY)


@icon("symbol-misc symbol-customicon")
def symbol_misc(c):
    c.part(c.rect(1, 8, 8, 15), BLUE_TONE)
    c.part(c.oval(11.6, 11.4, 3.8), RED_TONE)
    c.part(c.poly((8, 0), (12, 7), (4, 7)), YELLOW_TONE)


@icon("references type-hierarchy type-hierarchy-sub type-hierarchy-super")
def hierarchy(c):
    c.fill(
        c.line((8, 5), (8, 11), w=0.9) | c.line((3.5, 11), (3.5, 8), (12.5, 8), (12.5, 11), w=0.9),
        BLACK,
    )
    c.part(c.rect(5, 1, 11, 6), YELLOW_TONE)
    c.part(c.rect(1, 10, 7, 15), SKY_TONE)
    c.part(c.rect(9, 10, 15, 15), SKY_TONE)


@icon("call-incoming callhierarchy-incoming")
def call_incoming(c):
    c.part(c.rect(9, 3, 15, 13), PURPLE_TONE)
    arrow(c, 0, 8, 10, 8, GREEN_TONE, shaft=3, head=5, half=4.4)


@icon("call-outgoing callhierarchy-outgoing")
def call_outgoing(c):
    c.part(c.rect(1, 3, 7, 13), PURPLE_TONE)
    arrow(c, 6, 8, 16, 8, BLUE_TONE, shaft=3, head=5, half=4.4)


# ---- Buttons of the title bar ----
def caption_button(c, mark):
    """A raised button, 16 x 14 units, with the bevel of the classic window frame."""
    top, bottom = 1, 15
    whole = c.rect(0, top, 16, bottom)
    xs = [x for x, _ in whole]
    ys = [y for _, y in whole]
    left, right, first, last = min(xs), max(xs), min(ys), max(ys)
    c.fill(whole, FACE)
    c.fill({(x, y) for x, y in whole if x == left or y == first}, WHITE)
    c.fill(
        {
            (x, y)
            for x, y in whole
            if (x == right - 1 and y > first) or (y == last - 1 and x > left)
        },
        GRAY,
    )
    c.fill({(x, y) for x, y in whole if x == right or y == last}, rgb("404040"))
    mark(c)


def close_mark(c):
    # Two pixels wide at 16 pixels, and centered in the face of the button.
    for x0, x1 in ((4.5, 10.5), (10.5, 4.5)):
        stroke = c.line((x0, 4.5), (x1, 10.5), w=1)
        c.fill(stroke | {(x + 1, y) for x, y in stroke}, BLACK)


def maximize_mark(c):
    c.fill(c.ring(c.rect(3, 3, 12, 12), 0.7) | c.rect(3, 3, 12, 5), BLACK)


def restore_mark(c):
    for x, y in ((5, 3), (3, 6)):
        box = c.rect(x, y, x + 6, y + 6)
        c.fill(box, FACE)
        c.fill(c.ring(box, 0.7) | c.rect(x, y, x + 6, y + 2), BLACK)


icon("chrome-close")(lambda c: caption_button(c, close_mark))
icon("chrome-maximize")(lambda c: caption_button(c, maximize_mark))
icon("chrome-restore")(lambda c: caption_button(c, restore_mark))
icon("chrome-minimize")(lambda c: caption_button(c, lambda c: c.fill(c.rect(4, 10, 10, 12), BLACK)))


# ---- Text buttons of the find box ----
@icon("case-sensitive")
def case_sensitive(c):
    letters(
        c,
        [
            "  #       ",
            " # #      ",
            " # #   ## ",
            "#   #    #",
            "#####  ###",
            "#   # #  #",
            "#   #  ###",
        ],
        8,
        8,
        BLACK,
    )


@icon("whole-word")
def whole_word(c):
    letters(
        c,
        ["     #   ", "     #   ", " ##  ### ", "   # #  #", " ### #  #", "#  # #  #", " ### ### "],
        8,
        6,
        BLACK,
    )
    c.fill(c.rect(2, 12.5, 14, 13.5) | c.rect(2, 11, 3, 13.5) | c.rect(13, 11, 14, 13.5), NAVY)


@icon("regex")
def regex(c):
    letters(
        c,
        [
            "       #  ",
            "     # # #",
            "      ### ",
            "     # # #",
            "       #  ",
            "          ",
            "##        ",
            "##        ",
        ],
        8,
        8,
        BLACK,
    )


@icon("preserve-case")
def preserve_case(c):
    letters(
        c,
        [
            "  #   ### ",
            " # #  #  #",
            " # #  #  #",
            "#   # ### ",
            "##### #  #",
            "#   # #  #",
            "#   # ### ",
        ],
        8,
        8,
        BLACK,
    )


@icon("whitespace")
def whitespace(c):
    letters(
        c,
        [" ######", "### # #", "### # #", " ## # #", "  # # #", "  # # #", "  # # #", "  # # #"],
        8,
        8,
        BLACK,
    )


@icon("word-wrap")
def word_wrap(c):
    text_lines(c, 1, 15, 2, color=GRAY)
    text_lines(c, 1, 6, 12, color=GRAY)
    c.fill(c.line((1.5, 7.5), (13.5, 7.5), (13.5, 12.5), (10, 12.5), w=1), BLUE)
    c.fill(c.poly((10.4, 9.6), (10.4, 15.4), (7, 12.5)), BLUE)
