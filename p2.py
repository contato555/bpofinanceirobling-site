import os,re,glob
H=os.path.expanduser('~')
for root in [H+'/rpfiscal',H+'/ebe/v3/especialistablingerp',H+'/be/blingespecialista']:
    n=0
    for f in glob.glob(root+'/public/**/*.html',recursive=True):
        s=open(f,encoding='utf-8').read(); o=s
        s=re.sub(r'(assets/style\.css)(\?v=\d+)?"',r'\1?v=20261208"',s)
        s=re.sub(r'<img (?![^>]*style=)([^>]*class="footer-seal")',r'<img style="width:200px;height:auto;border-radius:0" \1',s)
        if s!=o: open(f,'w',encoding='utf-8').write(s); n+=1
    print(root,'paginas:',n)
