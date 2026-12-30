# 2. bölümün İngilizce altyazısı: altyazi/uret.py bu bölümün metni ve zamanlarıyla → altyazi/en.srt, en.ytt
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)));s=open('../altyazi/uret.py').read()
def r(a,b):
    global s;assert a in s,a;s=s.replace(a,b)
r("os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')","");r("ON=3.6","ON=.5");r("in(1,2,3)","in(1,2,3,4)");r("'sloths?|terror bird|turtle'","'Stegosaurus|stegosaurs?|Kentrosaurus|bison'");r("(?P<P>Purussaurus)","(?P<P>[Aa]llosaurus|Big Al)")
r("(?:about |around |over )?(?:a hundred and seventy pounds|","(?:about |around |over )?(?:a hundred and forty-seven million years|a hundred and fifty|a hundred and forty million years|ninety miles an hour|four and a half miles an hour|four and a half|three-ton|fifty-one|nineteen|seventeen|one in ten|an inch and a half|In 2014|In 2005|In 2021|1999|")
exec(s)
