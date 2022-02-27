import json

def ans(js):
    x = json.loads(js)
    for i in x['imdata']:
        y = i['l1PhysIf']
        z = y['attributes']
        #print(z)
        if z['dn'] == "topology/pod-1/node-201/sys/phys-[eth1/33]" or z['dn'] == "topology/pod-1/node-201/sys/phys-[eth1/34]" or z['dn'] == "topology/pod-1/node-201/sys/phys-[eth1/35]":
            print (z["dn"], end = " ")
            try:
                print (z["description"], end = " ")
            except:
                print("                            ", end = " ")
            print(z['fecMode'] + "   " + z['mtu'])
        
            


txt = open("sample-date.txt", "r") 
inf = txt.read()
#n_inf = json.dumps(inf)
print("Interface Status")
print("======================================================================================")
print("DN                                                 Description           Speed    MTU ")
print("------------------------------------------------- -------------------   -------  ------")
ans(inf)
