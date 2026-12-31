# dil/es.txt ve pt.txt -> ses/<d>1..4.txt (seslendirme metni, paragraflar İngilizceyle bire bir). {yazı|okunuş}
import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
P=[[1,6,7,11,12,22,25,31,36,43,49,57],[65,72,75,80,82,84,87,88,95,98,106,110],[112,113,129,131,134,139,143,146,149,156,162],[170,172,179,191,195,205,213,222,225,231,235]]
P[2]=[112,113,123,129,131,134,139,143,146,149,156,162]
par=lambda s:re.split(r'\n\s*\n',re.sub(r'\[\w+\]\s*','',s.strip()))
def satir(d):return [(int(a),b) for a,b in (l.split('|',1) for l in open(f'{d}.txt').read().splitlines()) if a.isdigit()]
oku=lambda t:re.sub(r'\{[^|{}]*\|([^{}]*)\}',r'\1',t);yaz=lambda t:re.sub(r'\{([^|{}]*)\|[^{}]*\}',r'\1',t)
if __name__=='__main__':
    ids=[i for i,_ in satir('es')];assert ids==[i for i,_ in satir('pt')],set(ids)^{i for i,_ in satir('pt')}
    for k in range(4):assert len(P[k])==len(par(open(f'../ses/{k+1}.txt').read())),(k+1,len(P[k]),len(par(open(f'../ses/{k+1}.txt').read())))
    B=sorted(sum(P,[]))
    for d in('es','pt'):
        S=satir(d)
        for k,q in enumerate(P):
            son=P[k+1][0] if k<3 else 999;Y=[]
            for j,a in enumerate(q):Y.append(' '.join(oku(t) for i,t in S if a<=i<(q[j+1] if j+1<len(q) else son)))
            t='\n\n'.join(Y);assert '{' not in t and all(Y);open(f'../ses/{d}{k+1}.txt','w').write(t+'\n');print(d,k+1,len(t),re.findall(r'\d+',t))
