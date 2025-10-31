import argparse
from part1 import run_part1
from part2 import run_part2

def build_parser():
    p = argparse.ArgumentParser(description="CSCI 6367 – Final Project")
    sub = p.add_subparsers(dest="command", required=True)

    p1 = sub.add_parser("part1", help="Problem I – CT image FFT/interpolation")
    p1.add_argument("--image", required=True, help="Path to lung CT image (jpg)")

    p2 = sub.add_parser("part2", help="Problem II – Denoising + Edge Detection")
    p2.add_argument("--image", required=True, help="Path to image (jpg)")
    p2.add_argument("--add-noise", action="store_true",
                    help="Add synthetic Gaussian noise before denoising")

    return p

def main():
    args = build_parser().parse_args()
    if args.command == "part1":
        run_part1(args.image)
    elif args.command == "part2":
        run_part2(args.image, add_noise=args.add_noise)

if __name__ == "__main__":
    main()
