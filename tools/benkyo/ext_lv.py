import sqlite3
_c=sqlite3.connect('jam.db'); G=dict(_c.execute("select literal,cast(grade as int) from character where grade is not null and grade!=''"))
def lv(w):
    m=0
    for x in w:
        if not '㐀'<=x<='鿿': continue
        g=G.get(x)
        try: b=x.encode('euc_jp'); ku=b[0]-0xa0 if len(b)==2 else 99
        except Exception: ku=99
        m=max(m, g if g and g<=6 else 7 if g==8 else 8 if ku<48 else 9 if ku<85 else 10)
    return m
