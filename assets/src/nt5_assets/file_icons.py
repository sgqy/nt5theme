"""The icons of files and folders.

`FILE_ICONS` maps a name to a drawing, and `FILES` tells which files use it: names of files,
extensions, and languages. An extension wins over a language in VS Code, so the languages only
help for files with an unusual name.
"""

from dataclasses import dataclass

from .palette import (
    BLACK,
    BLACK_TONE,
    BLUE,
    BLUE_TONE,
    BROWN_TONE,
    DARK_STEEL,
    GRAY,
    GREEN,
    GREEN_TONE,
    MANILA,
    MAROON,
    NAVY,
    ORANGE_TONE,
    PAPER,
    PURPLE_TONE,
    RED,
    RED_TONE,
    SKY,
    STEEL,
    TEAL_TONE,
    WHITE,
    YELLOW_TONE,
    Tone,
    rgb,
)
from .parts import (
    drum,
    folder,
    folder_open,
    gear,
    letters,
    page,
    sign,
    text_lines,
    window,
    word,
)
from .product_icons import globe_at
from .product_icons import key as key_drawing
from .product_icons import package as box_drawing
from .product_icons import picture as picture_drawing

FILE_ICONS = {}


@dataclass(frozen=True)
class Files:
    """The files that use one icon. Each field is a list with spaces between its items."""

    extensions: str = ""
    names: str = ""
    languages: str = ""


FILES = {}


def file_icon(name, extensions="", names="", languages=""):
    """Register a drawing and the files that use it."""

    def register(draw):
        FILE_ICONS[name] = draw
        FILES[name] = Files(extensions, names, languages)
        return draw

    return register


# ---- The icons without a type ----
@file_icon("folder")
def closed(c):
    folder(c)


@file_icon("folder-open")
def opened(c):
    folder_open(c)


@file_icon("root-folder")
def root_closed(c):
    folder(c, 0, 1, 14, 12)
    computer_mark(c)


@file_icon("root-folder-open")
def root_opened(c):
    folder_open(c, 0, 1, 15, 12)
    computer_mark(c)


def computer_mark(c):
    """The small computer that marks the folder of the workspace."""
    c.part(c.rect(8, 8, 16, 14), STEEL)
    c.fill(c.rect(9, 9, 15, 12.5), BLUE_TONE.dark)
    c.part(c.rect(7, 13, 16, 16), STEEL)


@file_icon("file")
def plain(c):
    page(c, 2, 0, 14, 16)


# ---- A page with a colored label, for source code ----
def label(text, tone):
    def draw(c):
        page(c, 2, 0, 14, 16)
        text_lines(c, 4, 12, (3, 8), (5, 11), color=GRAY)
        pattern = word(text)
        columns = max(len(row) for row in pattern)
        pen = max(1, min(int(c.scale + 0.5), (c.n - 2) // columns))
        width, height = min(c.n, columns * pen + 4), 5 * pen + 2 + 2 * pen
        bottom = c.n - 1
        band = {(x, y) for x in range(width) for y in range(bottom - height, bottom)}
        c.part(band, tone, bevel=False)
        red, green, blue = tone.base
        ink = BLACK if 0.3 * red + 0.59 * green + 0.11 * blue > 185 else WHITE
        letters(
            c, pattern, width / 2 / c.scale, (bottom - height / 2) / c.scale, ink,
            fit=columns * pen / c.scale + 0.01,
        )  # fmt: skip

    return draw


NAVY_TONE = Tone(rgb("203c90"), rgb("6080d0"), rgb("102060"), rgb("102060"), rgb("000820"))

for _name, _text, _tone, *_files in (
    ("c", "C", BLUE_TONE, "c", "", "c"),
    ("cpp", "C++", BLUE_TONE, "cpp cxx cc c++ ixx cppm inl ipp tpp", "", "cpp"),
    ("h", "H", PURPLE_TONE, "h hpp hxx hh h++", "", ""),
    ("csharp", "C#", GREEN_TONE, "cs csx cake", "", "csharp"),
    ("fsharp", "F#", PURPLE_TONE, "fs fsi fsx", "", "fsharp"),
    ("vb", "VB", TEAL_TONE, "vb bas frm cls vbs", "", "vb"),
    ("asm", "ASM", DARK_STEEL, "asm s nasm", "", "asm"),
    ("js", "JS", YELLOW_TONE, "js mjs cjs es6", "", "javascript"),
    ("jsx", "JSX", YELLOW_TONE, "jsx", "", "javascriptreact"),
    ("ts", "TS", BLUE_TONE, "ts mts cts", "", "typescript"),
    ("tsx", "TSX", BLUE_TONE, "tsx", "", "typescriptreact"),
    ("vue", "VUE", GREEN_TONE, "vue svelte astro", "", "vue svelte astro"),
    ("java", "JAV", ORANGE_TONE, "java jsp groovy gradle", "", "java groovy"),
    ("kotlin", "KT", PURPLE_TONE, "kt kts", "", "kotlin"),
    ("scala", "SCA", RED_TONE, "scala sbt", "", "scala"),
    ("clojure", "CLJ", GREEN_TONE, "clj cljs cljc edn", "", "clojure"),
    ("python", "PY", BLUE_TONE, "py pyw pyi pyx", "", "python"),
    ("ruby", "RB", RED_TONE, "rb erb rake gemspec", "gemfile rakefile", "ruby"),
    ("php", "PHP", PURPLE_TONE, "php phtml", "", "php"),
    ("perl", "PL", NAVY_TONE, "pl pm pod", "", "perl"),
    ("go", "GO", TEAL_TONE, "go", "go.mod go.sum go.work", "go"),
    ("rust", "RS", ORANGE_TONE, "rs", "", "rust"),
    ("zig", "ZIG", ORANGE_TONE, "zig zon", "", "zig"),
    ("swift", "SW", ORANGE_TONE, "swift", "", "swift"),
    ("objc", "M", BLUE_TONE, "m mm", "", "objective-c objective-cpp"),
    ("dart", "DRT", TEAL_TONE, "dart", "", "dart"),
    ("lua", "LUA", NAVY_TONE, "lua", "", "lua"),
    ("haskell", "HS", PURPLE_TONE, "hs lhs", "", "haskell"),
    ("elixir", "EX", PURPLE_TONE, "ex exs erl hrl", "", "elixir erlang"),
    ("ocaml", "ML", ORANGE_TONE, "ml mli", "", "ocaml"),
    ("julia", "JL", GREEN_TONE, "jl", "", "julia"),
    ("r", "R", BLUE_TONE, "r rmd", "", "r"),
    ("pascal", "PAS", RED_TONE, "pas dpr dpk lpr", "", "pascal"),
    ("fortran", "F", PURPLE_TONE, "f f77 f90 f95 f03", "", "fortran"),
    ("shader", "FX", PURPLE_TONE, "hlsl fx fxh glsl vert frag comp wgsl metal", "",
     "hlsl glsl wgsl shaderlab"),
    ("css", "CSS", BLUE_TONE, "css pcss", "", "css postcss"),
    ("scss", "SC", PURPLE_TONE, "scss sass less styl", "", "scss sass less stylus"),
    ("markdown", "MD", NAVY_TONE, "md markdown mdx rst adoc", "", "markdown restructuredtext"),
    ("yaml", "YML", MANILA, "yaml yml", "", "yaml dockercompose"),
    ("tex", "TEX", TEAL_TONE, "tex sty bib latex", "", "latex tex bibtex"),
    ("diff", "+/-", GREEN_TONE, "diff patch", "", "diff"),
    ("wasm", "WA", PURPLE_TONE, "wasm wat", "", ""),
    ("proto", "PB", TEAL_TONE, "proto graphql gql thrift", "", "proto3 graphql"),
):  # fmt: skip
    file_icon(_name, *_files)(label(_text, _tone))


# ---- Pages with a picture ----
@file_icon(
    "text",
    "txt text nfo",
    "readme license licence copying authors notice changelog license.txt",
    "plaintext",
)
def text(c):
    """The notepad: a block with a blue spine at the top."""
    c.part(c.rect(2, 1, 14, 16), PAPER, bevel=False)
    c.part(c.rect(2, 1, 14, 4), BLUE_TONE, bevel=False)
    for x in (4, 7, 10):
        c.fill(c.rect(x, 0, x + 1.2, 3), BLACK)
    text_lines(c, 4, 12, 6, 8, 10, (12, 9), color=BLUE)


@file_icon("log", "log", "", "log")
def log(c):
    text(c)
    c.part(c.oval(11.4, 11.4, 4.4), PAPER, bevel=False)
    c.fill(c.line((11.4, 9), (11.4, 11.4), (13.2, 11.4), w=1), NAVY)


@file_icon("json", "json jsonc json5 jsonl ndjson webmanifest", "", "json jsonc jsonl")
def json(c):
    page(c, 2, 0, 14, 16)
    letters(c, word("{}"), 8, 9, BLUE, fit=10)


@file_icon(
    "xml",
    "xml xsd xsl xslt xaml axaml csproj vcxproj fsproj props targets config rss atom plist resx",
    "",
    "xml xsl",
)
def xml(c):
    page(c, 2, 0, 14, 16)
    c.fill(c.line((6, 6), (3.8, 9), (6, 12), w=1) | c.line((10, 6), (12.2, 9), (10, 12), w=1), RED)
    c.fill(c.line((8.8, 5.4), (7.2, 12.6), w=1), BLUE)


@file_icon(
    "html",
    "html htm xhtml shtml mht url webloc ejs hbs cshtml razor",
    "",
    "html handlebars razor aspnetcorerazor",
)
def html(c):
    page(c, 3, 0, 15, 16)
    globe_at(c, 5.6, 10, 5.4)


@file_icon(
    "settings",
    "ini cfg conf cnf inf reg toml properties env editorconfig rc lock",
    ".editorconfig .env .npmrc .yarnrc .clang-format .clang-tidy .prettierrc .eslintrc "
    ".babelrc .condarc .dockerignore .vscodeignore .npmignore config",
    "ini toml properties dotenv",
)
def settings(c):
    """The notepad with a gear, as for a file with settings in Windows XP."""
    text(c)
    gear(c, 11, 11, 5)


@file_icon("batch", "bat cmd", "", "bat")
def batch(c):
    window(c, 0, 1, 16, 14)
    gear(c, 8, 9.4, 5.6)


@file_icon(
    "shell",
    "sh bash zsh fish ksh csh ps1 psm1 psd1 nu awk",
    ".bashrc .bash_profile .profile .zshrc .zprofile",
    "shellscript powershell",
)
def shell(c):
    window(c, 0, 1, 16, 15, body=BLACK)
    c.fill(c.line((3, 7), (5, 9), (3, 11), w=1), WHITE)
    c.fill(c.rect(6, 11, 10, 12), WHITE)


@file_icon("program", "exe com msi scr app appimage msix elf out")
def program(c):
    window(c, 0, 1, 16, 15)


@file_icon("library", "dll so dylib lib a o obj sys drv ocx ko pdb node pyd")
def library(c):
    page(c, 2, 0, 14, 16)
    gear(c, 6.4, 7, 4.6)
    gear(c, 10.4, 11.4, 4)


@file_icon(
    "build",
    "mk mak cmake ninja sln slnx bazel bzl",
    "makefile gnumakefile cmakelists.txt justfile build.ninja meson.build build.bazel",
    "makefile cmake",
)
def build(c):
    page(c, 2, 0, 14, 16)
    text_lines(c, 4, 12, (3, 8), 5, color=GRAY)
    c.part(c.line((3, 14), (9, 8), w=2.4), BROWN_TONE)
    c.part(c.poly((6, 6), (9, 4.4), (14.4, 10), (12, 12.4)), DARK_STEEL)


@file_icon(
    "docker",
    "dockerfile containerfile",
    "dockerfile containerfile docker-compose.yml docker-compose.yaml compose.yml compose.yaml",
    "dockerfile",
)
def docker(c):
    for x, y in ((3, 5), (6, 5), (9, 5), (6, 2), (9, 2)):
        c.part(c.rect(x, y, x + 3.6, y + 3.6), ORANGE_TONE, bevel=False)
    c.part(c.poly((0, 8), (12.6, 8), (14, 6), (16, 7.6), (13, 12), (9.6, 15), (3.4, 15)), BLUE_TONE)
    c.fill(c.rect(3, 10, 4.2, 11.2), WHITE)


@file_icon(
    "git",
    "gitignore gitattributes gitmodules gitkeep",
    ".gitignore .gitattributes .gitmodules .gitconfig .mailmap",
    "ignore git-commit git-rebase",
)
def git(c):
    c.part(c.poly((8, 0), (16, 8), (8, 16), (0, 8)), ORANGE_TONE)
    c.fill(c.line((6, 5), (6, 11), w=1) | c.line((6, 6), (10, 9), w=1), WHITE)
    for x, y in ((6, 4.8), (6, 11.2), (10.4, 9)):
        c.fill(c.oval(x, y, 1.3), WHITE)


@file_icon(
    "package",
    "",
    "package.json package-lock.json cargo.toml cargo.lock pyproject.toml "
    "uv.lock poetry.lock requirements.txt composer.json composer.lock yarn.lock "
    "pnpm-lock.yaml bun.lock bun.lockb gemfile.lock pom.xml build.gradle packages.config",
)
def packages(c):
    box_drawing(c)


@file_icon(
    "image",
    "png jpg jpeg jpe jfif gif bmp dib webp tif tiff avif heic jxl tga dds psd "
    "xcf raw exr hdr svg svgz wmf emf eps ai",
)
def image(c):
    picture_drawing(c)


@file_icon("icon", "ico icns cur ani")
def icon_file(c):
    c.part(c.rect(1, 1, 15, 15), PAPER, bevel=False)
    c.part(c.rect(3, 8, 8, 13), BLUE_TONE)
    c.part(c.oval(10.6, 10.6, 2.6), RED_TONE)
    c.part(c.poly((8, 2.4), (11.6, 8), (4.4, 8)), YELLOW_TONE)


@file_icon("audio", "wav mp3 flac ogg oga opus m4a aac wma aif aiff mid midi ape cue m3u")
def audio(c):
    page(c, 2, 0, 14, 16)
    c.fill(c.line((7, 11.4), (7, 4.6), (11.4, 3.6), (11.4, 10.2), w=1), NAVY)
    c.fill(c.rect(6.6, 4.4, 11.6, 6), NAVY)
    c.fill(c.oval(5.6, 11.8, 2.1, 1.8) | c.oval(10, 10.6, 2.1, 1.8), NAVY)


@file_icon("video", "avi mp4 m4v mkv mov wmv webm mpg mpeg flv srt ass vtt")
def video(c):
    c.part(c.rect(0, 2, 16, 14), BLACK_TONE, bevel=False)
    for x in (1.6, 4.6, 7.6, 10.6, 13.6):
        c.fill(c.rect(x, 3.2, x + 1.2, 4.4) | c.rect(x, 11.6, x + 1.2, 12.8), WHITE)
    c.fill(c.rect(2, 5.4, 14, 10.6), SKY)
    c.fill(c.poly((6.6, 5.8), (10.4, 8), (6.6, 10.2)), NAVY)


@file_icon(
    "archive",
    "zip 7z rar tar gz tgz bz2 xz zst lz lzma cab iso img jar war apk nupkg "
    "vsix whl deb rpm dmg par2",
)
def archive(c):
    """The folder with a zipper, as for a compressed folder in Windows XP."""
    folder(c)
    c.fill(c.rect(7, 4, 10, 13), DARK_STEEL.light)
    for i in range(5):
        y = 4.6 + i * 1.7
        c.fill(c.rect(7 if i % 2 else 8.5, y, 8.5 if i % 2 else 10, y + 0.9), BLACK)
    c.part(c.rect(7, 9, 10, 13), STEEL, bevel=False)


@file_icon("font", "ttf otf ttc woff woff2 eot fon fnt")
def font(c):
    page(c, 2, 0, 14, 16)
    letters(
        c, ["#######", "#  #  #", "   #   ", "   #   ", "   #   ", "   #   ", "  ###  "],
        8, 9, BLUE, fit=9,
    )  # fmt: skip


@file_icon("pdf", "pdf ps djvu epub")
def pdf(c):
    page(c, 2, 0, 14, 16)
    c.fill(
        c.line((8, 4.6), (7.4, 8), (4.4, 12.6), w=1.1)
        | c.line((7.4, 8), (9, 10), (12, 10.6), w=1.1)
        | c.line((5.4, 11), (9, 10), w=1.1),
        RED,
    )


@file_icon("table", "csv tsv xls xlsx xlsm ods parquet", "", "csv tsv")
def table(c):
    page(c, 2, 0, 14, 16)
    c.fill(c.rect(4, 5, 12, 14), GREEN)
    for y in (6, 8.4, 10.8):
        for x in (5, 8.6):
            c.fill(c.rect(x, y, x + 2.6, y + 1.4), WHITE)


@file_icon("document", "doc docx rtf odt wps hlp chm")
def document(c):
    page(c, 2, 0, 14, 16)
    letters(c, ["#   #", "#   #", "# # #", "# # #", " # # "], 8, 6.6, BLUE, fit=8)
    text_lines(c, 4, 12, 11, 13, color=GRAY)


@file_icon("slides", "ppt pptx odp key")
def slides(c):
    page(c, 2, 0, 14, 16)
    c.part(c.oval(8, 8.6, 4), ORANGE_TONE)
    c.fill(c.poly((8, 8.6), (8, 4), (12.6, 4), (12.6, 8.6)), WHITE)
    c.part(c.poly((8.6, 8), (8.6, 4), (12.2, 5), (12.6, 8)), RED_TONE, bevel=False)


@file_icon("database", "db sqlite sqlite3 mdb accdb sql dump bak dbf", "", "sql")
def database(c):
    page(c, 4, 0, 16, 14)
    drum(c, 0, 5, 11, 16, YELLOW_TONE)


@file_icon("binary", "bin dat hex rom dmp blob pak idx pack", "", "")
def binary(c):
    page(c, 2, 0, 14, 16)
    letters(c, word("01"), 8, 6.8, NAVY, fit=9)
    letters(c, word("10"), 8, 12, NAVY, fit=9)


@file_icon("certificate", "pem crt cer der pfx p12 csr asc gpg sig pub")
def certificate(c):
    c.part(c.rect(0, 1, 16, 12), MANILA)
    text_lines(c, 3, 13, 3.4, (5.6, 9), (7.8, 8), color=MAROON)
    c.part(c.poly((9, 10), (14, 10), (14, 16), (11.5, 14), (9, 16)), BLUE_TONE, bevel=False)
    c.part(c.oval(11.5, 9.4, 3), RED_TONE)


@file_icon("key", "ppk kdbx", "id_rsa id_ed25519 id_ecdsa authorized_keys known_hosts")
def key(c):
    key_drawing(c)


@file_icon("notebook", "ipynb", "", "jupyter")
def notebook(c):
    c.part(c.rect(3, 0, 15, 16), ORANGE_TONE)
    c.part(c.rect(6, 3, 13, 7), PAPER, bevel=False)
    for y in (2, 5, 8, 11, 13.6):
        c.part(c.rect(1, y, 5, y + 1.4), STEEL, bevel=False)


@file_icon("workspace", "code-workspace")
def workspace(c):
    window(c, 0, 1, 16, 15)
    c.fill(c.rect(1, 5, 5, 14), BLUE_TONE.base)
    text_lines(c, 7, 14, 7, (9, 12), 11, color=NAVY)


@file_icon("test", "spec.ts test.ts spec.js test.js spec.tsx test.tsx snap")
def test(c):
    page(c, 2, 0, 14, 16)
    text_lines(c, 4, 12, (3, 8), 5, 7, color=GRAY)
    sign(c, "check", 7, 8, 8)
