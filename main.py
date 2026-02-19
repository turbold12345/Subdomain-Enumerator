import argparse
from enumerator.core import SubdomainEnumerator
from enumerator.utils import validate_domain


def get_args():
    parser = argparse.ArgumentParser(
        description="Simple Subdomain Enumerator"
    )

    parser.add_argument("-d", "--domain", required=True,
                        help="Target domain (example.com)")

    parser.add_argument("-w", "--wordlist",
                        help="Custom wordlist file")

    parser.add_argument("-o", "--output",
                        help="Output file")

    return parser.parse_args()


if __name__ == "__main__":
    args = get_args()

    if not validate_domain(args.domain):
        print("Invalid domain format.")
        exit(1)

    enum = SubdomainEnumerator(
        domain=args.domain,
        wordlist_path=args.wordlist
    )

    enum.run()

    if args.output:
        enum.save(args.output)
