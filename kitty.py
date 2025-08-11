import io,typing,collections,operator,pprint

def byte_length(i):
    return (i.bit_length() + 7) // 8


class kittyCompile:
    def __init__(self):

        self.blocks = []
    def blks(self,code:str):
        code = code.replace("\n"," ").replace("\t"," ")
        while "  " in code:
            code = code.replace("  "," ")
        self.blocks.extend(code.split(" "))
    def symb(self,sy:str)->int:
        start = sy[0:2]
        print(sy,start)
        rst = sy.count("r")
        match start:
            case "mr":
                end = sy[-2:]
                print(end)
                if end == "rp":
                    return rst-1
                elif end == "ow":
                    if rst > 5: return 0xA5
                    return 0xC0 + rst
                elif end == "wp":
                    if sy[2] =="a":
                        pass
                    else:
                        if rst > 15: return 0xA5
                        return 0xF0 + rst
            case "pr":
                if rst > 15: return 0xA5
                return 0xD0+rst
            case "mi":
                ist = (sy.count("i")-1)
                if ist > 15: return 0xA5
                ast = (sy.count("a")-1)
                if ast > 15: return 0xA5
                return 0xA200 + (ist<<4)+ast
            case "me":
                return 0xA1
            case ":3":
                if sy[2] =="c":
                    S = sy.removeprefix(":3c")
                    if S[0] == "+":
                        S=S.removeprefix("+")
                        i = int(S)%255
                        return 0xAD00 + i
                    else:
                        S=S.removeprefix("-")
                        i = int(S)%255
                        return 0xAC00 + i
                else:
                    S = sy.removeprefix(":3")
                    if S[0] == "+":
                        S=S.removeprefix("+")
                        i = int(S)%255
                        return 0xAE00 + i
                    else:
                        S=S.removeprefix("-")
                        i = int(S)%255
                        return 0xAF00 + i
                
        return 0
    def symbols(self,f:typing.BinaryIO):
        for i in self.blocks:
            S =self.symb(i)
            f.write(S.to_bytes(byte_length(S)))
        
    
def splitByte(b): 
   lowerHalf = b & 15
   upperHalf = (b >> 4) & 15
   return upperHalf,lowerHalf

opp = (
    None,operator.add,operator.sub,operator.mul,operator.truediv,operator.mod
)

def kittyRun(F:typing.BinaryIO):
    f = io.BytesIO(F.read())
    reg = [0 for i in range(16)]
    q = collections.deque(maxlen=15)
    H = 0
    def token():
        t =f.read(1)
        u,l = splitByte(int.from_bytes(t))
        match u:
            case 0xD:
                reg[l-1] = int.from_bytes(f.read(1))
            case 0xF:
                q.append(reg[l-1])
            case 0xC:
                reg[2] = opp[l](reg[0],reg[1])
            case 0xA:
                if l == 1:
                    L = len(q)
                    for i in range(L):
                        I:int = q.popleft()
                        s =I.to_bytes().decode()
                        print(s,end="")
                    print()
                elif l ==2:
                    U,L = splitByte(int.from_bytes(f.read(1)))
                    reg[L] = reg[U]
                elif l ==0xC:
                    if reg[2]:
                        i = int.from_bytes(f.read(1))
                        f.seek(-i,1)
                    else: f.read(1)
                elif l ==0xD:
                    if reg[2]:
                        i = int.from_bytes(f.read(1))
                        f.seek(i,1)
                    else: f.read(1)
                elif l ==0xF:
                    i = int.from_bytes(f.read(1))
                    f.seek(-i,1)
                elif l ==0xE:
                    i = int.from_bytes(f.read(1))
                    f.seek(i,1)
    while H < f.getbuffer().nbytes:
        token()
        H = f.tell()
        
        
    
k = kittyCompile()
with open("test.kitty","r") as f:
    k.blks(f.read())
print(k.blocks)
F = io.BytesIO()
k.symbols(F)
F.seek(0)
with open("test.kitty.bin","wb") as f:

    f.write(F.read())
F.seek(0)
kittyRun(F)