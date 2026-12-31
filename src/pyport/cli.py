import argparse
import math

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog='pyport',
        description='Scan TCP ports on an IPv4 target or hostname'
    )

    parser.add_argument(
        'target', 
        help='IPV4 address or hostname to scan.'
    )

    parser.add_argument(
        '-p',
        '--ports',
        required=True, 
        help='Ports to scan (e.g 22,80,443)'
    )

    parser.add_argument(
        '--timeout',
        type=float,
        default=1.0, 
        help='Connection timeout in seconds (default: 1.0)'
    )

    args = parser.parse_args()

    if not math.isfinite(args.timeout) or args.timeout <=0:
        parser.error('Timeout must be greater than zero.')

    return args


def main() -> None:
    args = parse_args()
    print(args)

if __name__ == "__main__":
    main()