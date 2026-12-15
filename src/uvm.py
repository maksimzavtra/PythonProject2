OPCODES = {
    'LOAD_CONST': 120,
    'READ_MEM': 3,
    'WRITE_MEM': 88,
    'MOD': 111,
}


class Command:

    def __init__(self, name, operand):
        self.name = name
        self.operand = operand

    def __repr__(self):
        return 'A={}, B={}'.format(OPCODES[self.name], self.operand)


def parse_line(line):
    line = line.strip()
    if not line or line.startswith('#'):
        return None

    left, right = line.split('=', 1)
    left = left.strip()
    right = right.strip()

    if left == 'acc':
        if right.startswith('mem[acc'):
            offset = int(right.split('+')[1].split(']')[0])
            return Command('READ_MEM', offset)
        return Command('LOAD_CONST', int(right))

    if left.startswith('mem['):
        address = int(left[4:left.index(']')])
        if '%' in right:
            return Command('MOD', address)
        return Command('WRITE_MEM', address)

    raise ValueError('Unknown line: ' + line)


def parse_source(text):
    commands = []
    for line in text.splitlines():
        cmd = parse_line(line)
        if cmd is not None:
            commands.append(cmd)
    return commands

OPCODE_NAMES = {v: k for k, v in OPCODES.items()}


def encode(command):
    opcode = OPCODES[command.name]
    operand = command.operand
    return bytes([
        opcode | ((operand & 1) << 7),
        (operand >> 1) & 0xFF,
        (operand >> 9) & 0xFF,
        (operand >> 17) & 0xFF,
        (operand >> 25) & 0xFF,
    ])

def decode(data):
    b0, b1, b2, b3, b4 = data
    opcode = b0 & 0x7F
    name = OPCODE_NAMES[opcode]
    operand = ((b0 >> 7) & 1) | (b1 << 1) | (b2 << 9) | (b3 << 17) | (b4 << 25)
    return Command(name, operand)