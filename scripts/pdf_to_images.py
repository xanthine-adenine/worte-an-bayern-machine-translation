"""Convert a PDF into a directory of images."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import pymupdf

OUTPUT_DIR = Path("./output/")
DEFAULT_DPI = 300


def render_pdf(
    pdf: Path, output_dir: Path, overwrite: bool = False, dpi: int = DEFAULT_DPI
) -> int:
    if dpi <= 0:
        raise ValueError("DPI must be a positive integer")
    with pymupdf.open(pdf) as document:
        if not document.is_pdf:
            raise ValueError(f"{pdf} is not a PDF")
        if document.needs_pass:
            raise ValueError(f"{pdf} requires a password")

        page_count = len(document)
        digits = max(3, len(str(page_count)))
        output_dir.mkdir(parents=True, exist_ok=overwrite)
        with TemporaryDirectory(dir=output_dir) as staging:
            staging_dir = Path(staging)
            for number, page in enumerate(document, start=1):
                image = staging_dir / f"page_{number:0{digits}d}.png"
                page.get_pixmap(dpi=dpi).save(image)

            for existing in output_dir.glob("page_[0-9]*.png"):
                if not (staging_dir / existing.name).is_file():
                    raise ValueError(
                        f"{existing} has no matching page in {pdf}. Choose a new output directory."
                    )
            for image in staging_dir.iterdir():
                image.replace(output_dir / image.name)
    return page_count


def main() -> None:
    parser = argparse.ArgumentParser(description="Render each PDF page as a PNG.")
    parser.add_argument("pdf", type=Path, help="PDF to render")
    parser.add_argument(
        "-w",
        "--overwrite",
        action="store_true",
        help="Whether to overwite output or not (default: %(default)s)",
    )
    parser.add_argument(
        "-d",
        "--dpi",
        type=int,
        default=DEFAULT_DPI,
        help="Resolution in dots per inch (default: %(default)s)",
    )
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        help="Destination directory (default: <pdf_name>_images beside the PDF)",
    )
    args = parser.parse_args()
    output_dir = args.output_dir or OUTPUT_DIR / f"{args.pdf.stem}_images"
    try:
        count = render_pdf(args.pdf, output_dir, overwrite=args.overwrite, dpi=args.dpi)
    except (OSError, RuntimeError, ValueError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    print(f"Wrote {count} page images to {output_dir}")


if __name__ == "__main__":
    main()
