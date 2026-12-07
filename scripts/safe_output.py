"""Shared helper for the .pptx scripts: where a changed deck is written.

By default a changed deck is written to a folder named marked-output next to the
input files, under the same file name, so the original is never touched. The
original is overwritten only when the script is run with --overwrite-input.
"""
import os


def add_output_args(ap):
    ap.add_argument("--out-dir", default=None,
                    help="folder for changed decks (default: marked-output next to the input)")
    ap.add_argument("--overwrite-input", action="store_true",
                    help="save over the input .pptx instead of writing to the output folder")


def output_path(src, args):
    """Return the path to save to for input file src."""
    if args.overwrite_input:
        return src
    out_dir = args.out_dir or os.path.join(os.path.dirname(os.path.abspath(src)), "marked-output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, os.path.basename(src))
