def ipToBin(ip):
    x = 0
    for n in ip:
        x = x << 8
        x = x + n

    return x

def binToIp(bn):
    x = []

    while bn > 0:
        x.append(str(bn & 255))
        bn = bn >> 8

    x.reverse()

    return ".".join(x)

def makeMask(m):
    x = 0
    for i in range(m):
        x = x << 1
        x = x + 1
    
    x = x << (32 - m)

    return x


while True:
    try:

        valido = False
        while not valido:
            valido = True

            ent = input().split("/")

            if len(ent) != 2:
                print("Ip invalido")
                valido = False
                continue

            mask = int(ent[1])

            if mask > 30 or mask < 1:
                print("Ip invalido")
                valido = False
                continue


            ip = [int(i) for i in ent[0].split(".")]
           
            for i in ip:
                if i > 255 or i < 0:
                    print("Ip invalido")
                    valido = False
                    break

        binIp = ipToBin(ip)
        binMask = makeMask(mask)

        binRede = binIp & binMask
        binBroadcast = binRede | (makeMask(32 - mask) >> mask)

        print("Rede: " + binToIp(binRede))
        print("Broadcast: " + binToIp(binBroadcast))
        print("Hosts: de " + binToIp(binRede + 1) + " a " + binToIp(binBroadcast - 1))

    except EOFError:
        break