import argparse
import json
from uvm import decode


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('program')
    parser.add_argument('dump')
    parser.add_argument('--start', type=int, default=0)
    parser.add_argument('--end', type=int, default=255)
    args = parser.parse_args()

    with open(args.program, 'rb') as f:
        data = f.read()

    commands = []
    for i in range(0, len(data), 5):
        commands.append(decode(data[i:i + 5]))

    memory = [0] * 1024
    acc = 0
    pc = 0

    while pc < len(commands):
        cmd = commands[pc]
        if cmd.name == 'LOAD_CONST':
            acc = cmd.operand
        elif cmd.name == 'READ_MEM':
            acc = memory[acc + cmd.operand]
        elif cmd.name == 'WRITE_MEM':
            memory[cmd.operand] = acc
        elif cmd.name == 'MOD':
            memory[cmd.operand] = memory[cmd.operand] % acc
        pc += 1

    dump = {
        'acc': acc,
        'start': args.start,
        'end': args.end,
        'memory': memory[args.start:args.end + 1],
    }
    with open(args.dump, 'w') as f:
        json.dump(dump, f)


if __name__ == '__main__':
    main()