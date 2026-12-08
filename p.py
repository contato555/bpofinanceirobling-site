import os, re, glob, shutil, time, urllib.request, subprocess
H=os.path.expanduser('~')
SITES=[('rp-fiscal-site',H+'/rpfiscal'),('especialista-bling-erp',H+'/ebe/v3/especialistablingerp'),('bling-especialista',H+'/be/blingespecialista')]
SEL=['selo-prata-bling.webp','selo-prata-bling-branco.webp','selo-prata-bling-horizontal.webp','selo-prata-bling-horizontal-branco.webp']
data={n:urllib.request.urlopen('https://www.bpofinanceirobling.com.br/selos/'+n).read() for n in SEL}
TXT=[('parceira certificada Top Especialista Bling','parceira Prata do Bling'),('parceiros certificados Top Especialista Bling','parceiros Prata do Bling'),
('parceira Top Especialista Bling','parceira Prata do Bling'),('Parceiro Top Especialista Bling','Parceiro Prata Bling'),
('Top Especialista Bling','Parceiro Prata Bling'),('Top Especialista','Parceiro Prata')]
CSS='\n.footer-seal{width:200px!important;height:auto!important;border-radius:0!important}\n.seal-row img{width:96px!important;height:auto!important}\n'
stamp=time.strftime('%Y%m%d%H%M')
for site,root in SITES:
    pub=root+'/public'
    if not os.path.isdir(root+'/public-bkp-selo'): shutil.copytree(pub,root+'/public-bkp-selo')
    os.makedirs(pub+'/assets',exist_ok=True)
    for n,b in data.items(): open(pub+'/assets/'+n,'wb').write(b)
    css=pub+'/assets/style.css'
    c=open(css,encoding='utf-8').read()
    if 'selo-prata' not in c and '.footer-seal{width:200px' not in c: open(css,'a',encoding='utf-8').write(CSS)
    n_img=n_txt=n_add=0
    for f in glob.glob(pub+'/**/*.html',recursive=True):
        s=open(f,encoding='utf-8').read(); o=s
        def rep(m):
            t=m.group(0)
            if 'footer-seal' in t:
                t=t.replace('selo-top-especialista-bling.png','selo-prata-bling-horizontal-branco.webp')
            else:
                t=t.replace('selo-top-especialista-bling.png','selo-prata-bling.webp')
            t=re.sub(r'\swidth="\d+"','',t); t=re.sub(r'\sheight="\d+"','',t)
            t=t.replace('<img','<img width="200" height="48"' if 'footer-seal' in t else '<img width="96" height="105"',1)
            return t
        s=re.sub(r'<img[^>]*selo-top-especialista-bling\.png[^>]*>',rep,s)
        for a,b in TXT: s=s.replace(a,b)
        if site=='rp-fiscal-site' and 'selo-prata-bling' not in s and '<footer' in s:
            i=s.find('<footer'); j=s.find('</p>',i)
            if j>0 and j<s.find('</footer>',i):
                depth=f[len(pub)+1:].count('/')
                pre='../'*depth
                s=s[:j+4]+'<img class="footer-seal" width="200" height="48" src="'+pre+'assets/selo-prata-bling-horizontal-branco.webp" alt="RP Consultoria: Parceiro Prata Bling" loading="lazy" style="display:block;margin:22px 0 14px">'+s[j+4:]
                n_add+=1
        if s!=o: open(f,'w',encoding='utf-8').write(s); n_img+=1
    print(site,'paginas alteradas:',n_img,'selo novo no rodape:',n_add,'restou Top:',subprocess.run('grep -rl "Top Especialista\\|selo-top" '+pub+' --include=*.html | wc -l',shell=True,capture_output=True,text=True).stdout.strip())
print('FIM_PATCH')
