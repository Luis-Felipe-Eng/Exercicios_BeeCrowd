while True:
    try:
        string = input()
        i = 0
        r = ""
        for c in string:
            if c != " ":
                if i % 2 == 0:
                    r += c.upper()
                else:
                    r += c.lower()
                i += 1
            else:
                r += " "

        print(r)
    except EOFError:
        break
