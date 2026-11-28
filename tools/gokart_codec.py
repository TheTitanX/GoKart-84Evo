from pathlib import Path
import struct
# TI-83 Link Protocol Guide: https://debrouxl.github.io/tilp-linkguide/ti83/tokens.html
TOKENS={
0x04:'→',0x06:'[',0x0e:'ᵀ',0x10:'(',0x11:')',0x29:' ',0x2a:'"',0x2b:',',0x2d:'!',0x3a:'.',0x3e:':',0x3f:'\n',0x40:' and ',0x6a:'=',0x6b:'<',0x6c:'>',0x6e:'≥',0x6f:'≠',0x70:'+',0x71:'-',0x82:'*',0x83:'/',0xad:'getKey',0xaf:'?',0xb0:'⁻',0xba:'fPart(',0xce:'If ',0xcf:'Then',0xd0:'Else',0xd1:'While ',0xd3:'For(',0xd4:'End',0xd6:'Lbl ',0xd7:'Goto ',0xd8:'Pause ',0xde:'Disp ',0xe0:'Output(',0xe1:'ClrHome',0xe6:'Menu(',
}
TOKENS={bytes([k]):v for k,v in TOKENS.items()}
TOKENS.update({bytes([c]):chr(c) for c in [*range(48,58),*range(65,91)]})
TOKENS.update({b'\xbb\x0a':'randInt(',b'\xbb\x54':'DelVar ',b'\x62\x17':'b'})

def parse(data):
    def u16(offset): return struct.unpack_from('<H',data,offset)[0]
    if data[:11]!=b'**TI83**\x1a\x0a\x00': raise ValueError('Not an original TI-83 file')
    if len(data)!=57+u16(53) or u16(55)!=11 or u16(57)!=u16(68) or u16(57)!=u16(70)+2 or len(data)!=74+u16(70): raise ValueError('Inconsistent size')
    if data[59] not in (5,6): raise ValueError('Not a program')
    if sum(data[55:-2])&65535 != u16(len(data)-2): raise ValueError('Bad checksum')
    return data[72:-2]

def decode(raw):
    out=[]; i=0
    while i<len(raw):
        token=raw[i:i+2] if raw[i] in (0xbb,0x62) else raw[i:i+1]
        if token not in TOKENS: raise ValueError(f'Unknown token {token.hex()} at {i}')
        out.append(TOKENS[token]); i+=len(token)
    return ''.join(out)

REVERSE=sorted(((s,b) for b,s in TOKENS.items()),key=lambda t:-len(t[0]))
def encode(source):
    out=bytearray(); i=0
    while i<len(source):
        for s,b in REVERSE:
            if source.startswith(s,i): out.extend(b); i+=len(s); break
        else: raise ValueError(f'Unknown source token at {i}: {source[i:i+24]!r}')
    return bytes(out)

def rebuild(template,source):
    parse(template)
    raw=encode(source)
    p=lambda n:struct.pack('<H',n)
    section=p(11)+p(len(raw)+2)+template[59:68]+p(len(raw)+2)+p(len(raw))+raw
    return template[:53]+p(len(section))+section+p(sum(section)&65535)

if __name__ == '__main__':
    import argparse
    cli=argparse.ArgumentParser(description='Lossless GoKart TI-83 source codec (limited token subset)')
    sub=cli.add_subparsers(dest='action', required=True)
    for action in ('decode','build','verify'):
        cmd=sub.add_parser(action)
        cmd.add_argument('binary',type=Path)
        cmd.add_argument('source',type=Path)
        if action=='build': cmd.add_argument('output',type=Path)
    a=cli.parse_args()
    b=a.binary.read_bytes()
    if a.action=='decode':
        a.source.write_bytes(decode(parse(b)).encode('utf-8'))
    else:
        s=a.source.read_bytes().decode('utf-8').replace('\r\n','\n')
        result=rebuild(b,s)
        if a.action=='build':
            a.output.write_bytes(result)
        elif result != b:
            raise SystemExit('Source and binary differ')
        else:
            print('Verified: source round-trips byte-for-byte; checksum valid')
