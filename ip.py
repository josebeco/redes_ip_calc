def makeIp(ip: list[int], i: int,j: int):
    r = str(ip[i])
    i += 1

    while i <= j:
        r += "." + str(ip[i])
        i += 1
    return r

while True:
    try:

        valido = False
        while not valido:
            ip = [int(i) for i in input().split(".")]
            valido = True

            for i in ip:
                if i > 255 or i < 0:
                    print("Ip invalido")
                    valido = False
                    break

        print("------------------------------------------------------")
        resp = ""

        if ip[0] > 224 or ip[0] < 1:
            resp = "Ip invalido"
        elif ip[0] < 128:
            rede = makeIp(ip, 0, 0)
            resp = "Classe A" + "\nRede: " + rede + ".0.0.0\nBroadcast: " + rede + ".255.255.255\nInicio: " + rede + ".0.0.1\nFim: " + rede + ".255.255.254"
        elif ip[0] < 192: 
            rede = makeIp(ip, 0, 1)
            resp = "Classe B" + "\nRede: " + rede + ".0.0\nBroadcast: " + rede + ".255.255\nInicio: " + rede + ".0.1\nFim: " + rede + ".255.254"
        elif ip[0] < 224:
            rede = makeIp(ip, 0, 2)
            resp = "Classe C" + "\nRede: " + rede + ".0\nBroadcast: " + rede + ".255\nInicio: " + rede + ".1\nFim: " + rede + ".254"
            

        print(resp)
        print("------------------------------------------------------")
    except EOFError:
        break
        