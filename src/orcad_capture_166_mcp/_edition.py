"""Edition-specific constants (the only file that differs between Capture releases)."""

PRODUCT = "OrCAD Capture 16.6"
PACKAGE = "orcad_capture_166_mcp"
SERVER_NAME = "orcad-capture-166"
DEFAULT_PORT = 47166
# Searched in order when --cdsroot / CDSROOT are not given.
DEFAULT_CDSROOTS = [
    r"C:\Cadence\SPB_16.6",
    r"C:\Cadence\SPB_16.6-2012",
    r"C:\Cadence\OrCAD_16.6_Lite",
]
