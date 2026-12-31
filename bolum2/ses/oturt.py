# 2. bölüm dublajı: ses/dil/oturt.py bu bölümün 4 parçası ve yollarıyla. python3 oturt.py es
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)));s=open('../../ses/dil/oturt.py').read()
def r(a,b):
    global s;assert a in s,a;s=s.replace(a,b)
r("os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..');","");r("(1,2,3)","(1,2,3,4)");r("dil/{d}","{d}")
exec(s)
