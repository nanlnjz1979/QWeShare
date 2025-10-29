import argparse

from .core import share


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="qweshare",
        description="QWeShare 简易 CLI：分享一段内容到指定目标",
    )
    parser.add_argument("content", nargs="?", default="Hello", help="要分享的内容")
    parser.add_argument("-t", "--target", default="public", help="分享目标")

    args = parser.parse_args()
    result = share(args.content, args.target)
    print(result)


if __name__ == "__main__":
    main()