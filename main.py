"""Copy the wordless proud-cat illustration to /output/entry.png.

Gate: a whole PNG or JPEG, at most 1 MiB and 1024x1024 pixels.
The shipped entry.png is 1024x1024 and well under the size cap.
Standard library only; no image library is needed in the grader.
The copy is deliberately byte-for-byte: re-encoding could shift colours
or soften edges, and the judged artefact should be exactly the shipped
illustration, not a recompressed approximation of it.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    os.makedirs("/output", exist_ok=True)
    destination = "/output/entry.png"
    # Copy bytes verbatim so the judged image is exactly the shipped one.
    shutil.copyfile(source, destination)
    # Best-effort only: make the output world-readable for the grader,
    # but never fail the run over permissions on a file already written.
    try:
        os.chmod(destination, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
