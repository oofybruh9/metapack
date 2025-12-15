#! /usr/bin/env python3
import argparse, sys
from metapacktexts import get_mode_texts
#################################################
# metapack: a bauh-like package management tool #
#              created by oofybruh9             #
#################################################
#               modes of operation:             #
#############################################################################
# gen z mode: updates help texts to be more "relatable" for the boys        #
# funny mode: makes your life 1000000x more annoying with silly help texts  #
# lowercase mode: makes help texts lowercase because dont like uppercase    #
# normal mode: standard help texts because you're boring                    #
# more modes may be added in the future, just wait and see, you silly goose #
#############################################################################
#            yes i did add boxes around this because i can :P               #
#            enjoy your package manager or somthing like that               #
#                                                   - oofybruh9, 2025-2025  #
#############################################################################

funny_mode = False
gen_z_mode = False
lowercase_mode = False

def main():
    txtxtxt = get_mode_texts(funny_mode, gen_z_mode, lowercase_mode)
    parser = argparse.ArgumentParser("metapack", description=txtxtxt.help_text)
    parser.add_argument("command", choices=["install", "remove", "update", "upgrade", "list", "gui", "search"], help=txtxtxt)
    parser.add_argument("--direct", "-d", type=str, help=txtxtxt.direct_text)
    parser.add_argument("--backend", "-b", type=str, help=txtxtxt.backend_text)
    parser.add_argument("--confirm", action="store_true", help=txtxtxt.confirm_text)
    parser.add_argument("--break-packages", action="store_true", help=txtxtxt.break_packages_text)
    parser.add_argument("package", type=str, nargs="?", help=txtxtxt.package_text)
    args = parser.parse_known_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)

    if args.command == "install":
        if not args.package:
            print("Error: Package name is required for install command.")
            sys.exit(1)
        print(f"Installing package: {args.package}")
        # Add installation logic here

    elif args.command == "remove":
        if not args.package:
            print("Error: Package name is required for remove command.")
            sys.exit(1)
        print(f"Removing package: {args.package}")
        # Add removal logic here

    elif args.command == "update":
        print("Updating all packages...")
        # Add update logic here

    elif args.command == "list":
        print("Listing all installed packages...")
        # Add listing logic here

if __name__ == "__main__":
    main()