"""CLI for latticeforge."""
import argparse
import logging
import sys

def main():
    parser = argparse.ArgumentParser(prog="latticeforge", description="Post-quantum crypto toolkit")
    sub = parser.add_subparsers(dest="command")

    kg = sub.add_parser("keygen", help="Generate keypair")
    kg.add_argument("--scheme", choices=["kyber512","kyber768","kyber1024","dilithium2","dilithium3","dilithium5"])

    sign = sub.add_parser("sign", help="Sign message")
    sign.add_argument("--scheme", default="dilithium3")
    sign.add_argument("--sk", required=True)
    sign.add_argument("--message", required=True)

    args = parser.parse_args()
    if not args.command: parser.print_help(); sys.exit(1)
    logging.basicConfig(level=logging.INFO)

    if args.command == "keygen":
        if "kyber" in args.scheme:
            from .kyber import Kyber
            pk, sk = Kyber(args.scheme).keygen()
        else:
            from .dilithium import Dilithium
            pk, sk = Dilithium(args.scheme).keygen()
        print(f"Public key: {pk.hex()[:64]}...")
        print(f"Secret key: [REDACTED]")

if __name__ == "__main__": main()
