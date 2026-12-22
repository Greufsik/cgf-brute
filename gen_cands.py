import os, itertools
def build(rock=2000000):
    cands, seen = [], set()
    def add(x):
        x = x.strip()
        if x and x not in seen:
            seen.add(x); cands.append(x)
    BASES = """cergif cergiffff cergifffff cergiffffff cergiffff3 cergifskins cergif_skins cergif-skins
studentiknn studentik unlucky134 unlucky lucky wiwiwi wiwiwi123 wiwi manager funtime funtime26 kfg
kfg26 skins skin admin root cergif26 cergif263 cergif2026 cergif2025 cergif2024 cergif123 cergifgg
cergifwp cergifru cergifpro cergifmain cergifdev cergifbot cergiftg cergifkey cergifmod cergifmc
cergifjava cergifjar cergifv10 cergifv11 cergif27 cergif150 cergif134 cergifnn cergifkzn cergif228
nn kzn nizhny nizhniy 52 522 artem saha danil maxs kirill dima sasha egor misha volga oka veta
serov bor dzerzhinsky pavlovo semechinov kstovo dmitrov vyksa sokolsk lyskovo balahna vetluga
cergifmanager managerbot cergiftgbot cergifmanagerbot cergifguard cergifmanager26""".split()
    SUFF = """'' 1 12 123 1234 12345 123456 1234567 12345678 123456789 1234567890 01 007 11 13 137 2024 2025 2026
26 263 ! !! @ # . .ru gg wp ka top pro main da net ru 999 777 555 000 100 1000 qwe asd zxc 1q2w3e
1q2w3e4r qazwsx zaq12wsx password admin root toor pass test demo hello qwerty 1111 2222 1212 0000
6969 6666 8888 123qwe 1234qwe q1w2e3r4 q1w2e3 yb1234 dt1234 su v1 v2 v10 v11 27 150 134 26.3 tg bot key
keys hwid guard license mod mc minecraft fabric forge java jar dev prod live site web www api
123abc abc123 zxcvbnm asdfgh passw0rd P@ssw0rd qwe123 asd123 zxc123 1qaz2wsx 1q2w3e4r5t pq0.98
rctyhb dbrqb ghbdtn jdr2 k16 n17 2009 2010 2011 2012 2008 2007 2006 2005 07 08 09 10 00 001 002
100500 111 222 333 444 5555 666 7777 888 9999 12345a a123456 aa123456 ab123456 12qwaszx 111111
000000 123123 112233 121212 777777 555555 666666 888888 999999 1111111 12344321 1q2w3e4r5t6y
7777777 aaaa aaa zzz xzz ccc vvp bbv bdd 228 009001 ni йцукен пароль привет сука блять матюк
qweqwe zxczxc asdfghjkl йцукенгшщзхъ фывапролджэ ёцукенгшщзхъ дсукфхгщзъю ячгфхгщзъю
сука123 пиздец228 димон2007 кринж2008 норм2006 топ1234 лол123 кек123 чли123
nn kzn 52 52rus ni artemka danilkirill sashka egorik""".split()
    for b in ['cergif','Cergif','CERGIF','cergiffff','cergifffff','cergiffffff','studentiknn','Studentiknn',
              'Unlucky134','unlucky134','wiwiwi','Wiwiwi','WiWiWi','cergifskins','cergif_manager_bot',
              'funtime','kfg','admin','root','123456','password','qwerty','cergif123','cergif2026',
              'cergif123456','studentiknn123','unlucky134123','Cergif123','Cergif2026','Studentiknn123',
              'cergif.skins','cergifskins26','cergifskins123','cergif26.3','cergif263','Cergif263',
              'cergifv11','Cergif11','cergif11','wiwiwi123','Wiwiwi123','unlucky','Unlucky','134','1337',
              'cergifffff123']:
        add(b)
    for b in BASES:
        for s in SUFF:
            for c in (b+s, (b+s).upper(), (b+s).capitalize()): add(c)
            if s:
                for c in (b+'_'+s, (b+'_'+s).upper(), (b+'_'+s).capitalize()): add(c)
    for fn in ('10k-most-common.txt','wordlist.txt'):
        if os.path.exists(fn):
            for line in open(fn, encoding='utf-8', errors='ignore'): add(line.strip())
    if os.path.exists('rockyou.txt'):
        n = 0
        with open('rockyou.txt','rb') as f:
            for raw in f:
                if n >= rock: break
                try: add(raw.decode('utf-8','ignore').strip()); n += 1
                except Exception: pass
    return cands
if __name__ == '__main__':
    import sys
    c = build(int(sys.argv[1]) if len(sys.argv)>1 else 2000000)
    with open('cands.txt','w',encoding='utf-8') as f: f.write('\n'.join(c))
    print('wrote', len(c))
