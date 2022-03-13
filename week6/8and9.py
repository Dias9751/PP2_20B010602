import re
def splt_up(txt, n_str):
    u = re.search('[A-Z]', txt)
    if u != None:
        n_str = n_str + txt[:u.start()] + " " + txt[u.start()]
        txt = txt[u.start()+1::]
        splt_up(txt, n_str)
    else:
        print(n_str + txt)

txt = input()
splt_up(txt, "")