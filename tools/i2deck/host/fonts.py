"""Fonts for the host harness. Since Tracker CE 1.1 the Tracker's fonts 0-4
are Roboto Mono (core/libs/fonts; Liberation Sans moved to the SD card as an
option). gen_metrics.py takes their widths from the firmware's own font
tables, so measuring is exact; render.py draws them with Liberation Mono, a
monospace stand-in. The FT812 ROM fonts are approximated with DejaVu."""
DEJAVU = "/usr/share/fonts/truetype/dejavu/"
LIBERATION = "/usr/share/fonts/truetype/liberation/"
REG = LIBERATION + "LiberationMono-Regular.ttf"
BOLD = LIBERATION + "LiberationMono-Bold.ttf"
ROM = DEJAVU + "DejaVuSans.ttf"

# font id -> the firmware's font table (core/libs/fonts/<name>_L4.cpp)
FIRMWARE = {
    4: "RobotoMono-Regular_12",
    0: "RobotoMono-Light_14",
    2: "RobotoMono-Regular_14",
    1: "RobotoMono-Light_17",
    3: "RobotoMono-Bold_17",
}

# font id -> (ttf, pixel size, line height)
FONTS = {
    4: (REG, 12, 14),   # 12 regular
    0: (REG, 14, 16),   # 14 light
    2: (REG, 14, 16),   # 14 regular (was 14 bold before CE 1.1)
    1: (REG, 17, 20),   # 17 light
    3: (BOLD, 17, 20),  # 17 bold
    27: (ROM, 16, 20),
    28: (ROM, 20, 25),
    29: (ROM, 23, 28),
    30: (ROM, 29, 36),
    31: (ROM, 40, 49),
}
