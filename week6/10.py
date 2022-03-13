import re
def splt_up(txt, n_str):
    u = re.search('[A-Z]', txt)
    if u != None:
        n_str = n_str + txt[:u.start()]+ "_" +txt[u.start()].lower()
        txt = txt[u.start()+1:]
        splt_up(txt, n_str)
    else:
        if n_str[0]=="_":
            print(n_str[1:])
        else:
            print(n_str + txt)

txt = input()
splt_up(txt, "")