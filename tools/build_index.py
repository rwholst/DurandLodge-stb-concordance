import subprocess, json, re, os, glob, sys
root=sys.argv[1] if len(sys.argv)>1 else '.'
files=[f for f in glob.glob(root+'/**/*.pdf',recursive=True) if re.match(r'\d{4}-\d{2}-',os.path.basename(f))]
seen={}
for f in files: seen[os.path.basename(f)]=f
docs=[]
for name in sorted(seen):
    f=seen[name]
    out=subprocess.run(['pdftotext','-enc','UTF-8',f,'-'],capture_output=True,text=True).stdout
    pages=out.split('\f')
    if pages and not pages[-1].strip(): pages=pages[:-1]
    clean=[]
    for p in pages:
        p=re.sub(r'-\n(?=[a-z])','',p)          # rejoin hyphenated words
        p=re.sub(r'\s+',' ',p).strip()
        clean.append(p)
    stem=name[:-4]
    docs.append({'id':stem,'y':int(stem[:4]),'m':int(stem[5:7]),'t':stem[8:],
                 'u':'https://www.durandlodge.com/s/'+stem.replace("'","").replace(' ','-')+'.pdf','p':clean})
json.dump(docs,open('data/docs.json','w'),ensure_ascii=False)
w=sum(len(' '.join(d['p']).split()) for d in docs)
print(len(docs),'docs',sum(len(d['p']) for d in docs),'pages',w,'words',os.path.getsize('docs.json')//1024,'KB')
low=[(d['id'],len(' '.join(d['p']).split())) for d in docs if len(' '.join(d['p']).split())<500]
print('low-text:',low)
