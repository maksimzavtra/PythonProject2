import argparse
from uvm import parse_source, encode


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('source')
    parser.add_argument('output')
    parser.add_argument('--test', action='store_true')
    args = parser.parse_args()

    with open(args.source, 'r') as f:
        text = f.read()

    commands = parse_source(text)
    binary = b''.join(encode(cmd) for cmd in commands)

    with open(args.output, 'wb') as f:
        f.write(binary)

    print('Assembled {} commands'.format(len(commands)))

    if args.test:
        for cmd in commands:
            print(repr(cmd))
            data = encode(cmd)
            print(', '.join('0x{:02X}'.format(b) for b in data))


if __name__ == '__main__':
    main()