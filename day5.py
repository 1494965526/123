'''
d={"z":123,"l":456}
d["w"]=678
d["z"]=111
d.pop("l")
print(d.get("z"))
print(d)
'''
'''
print("输入")
c=input()
d={"a":c}
print(d)
'''
c = input()
v = {}

for ch in c:
    v[ch] = v.get(ch, 0) + 1

print(v)
