import re,os,json,sys
SRC='/workspace/solidcraft-docs-uk/repo/src'
OUT='/workspace/solidcraft-docs-uk/chunks'
os.makedirs(OUT,exist_ok=True)
MAX=9000
def split_blocks(text):
    lines=text.split('\n')
    blocks=[];cur=[];incode=False;fence=None
    for ln in lines:
        m=re.match(r'\s*(```+|~~~+)',ln)
        if m and not incode:
            incode=True;fence=m.group(1)[:3]
        elif m and incode and ln.strip().startswith(fence):
            incode=False
        if not incode and re.match(r'#{1,6} ',ln) and cur:
            blocks.append('\n'.join(cur));cur=[]
        cur.append(ln)
    if cur: blocks.append('\n'.join(cur))
    return blocks
manifest=[]
files=sorted(os.path.relpath(os.path.join(r,f),SRC) for r,_,fs in os.walk(SRC) for f in fs if f.endswith('.md') and f!='SUMMARY.md')
for f in files:
    text=open(os.path.join(SRC,f)).read()
    blocks=split_blocks(text)
    chunks=[];cur=''
    for b in blocks:
        if cur and len(cur)+len(b)+1>MAX:
            chunks.append(cur);cur=b
        else:
            cur=b if not cur else cur+'\n'+b
    if cur: chunks.append(cur)
    # further split oversized chunks at blank lines outside code
    final=[]
    for c in chunks:
        if len(c)<=MAX*1.6: final.append(c); continue
        parts=[];p=[];incode=False
        for ln in c.split('\n'):
            if re.match(r'\s*(```|~~~)',ln): incode=not incode
            if not incode and len('\n'.join(p))>MAX and (ln.strip()=='' or re.match(r'\s*([-*+] |\d+\. |\|)',ln)):
                p.append(ln);parts.append('\n'.join(p));p=[]
            else:
                p.append(ln)
        if p: parts.append('\n'.join(p))
        final+=parts
    assert '\n'.join(final)==text, f
    for i,c in enumerate(final):
        name=f.replace('/','__')+f'.{i:03d}'
        open(os.path.join(OUT,name),'w').write(c)
        manifest.append({'file':f,'i':i,'name':name,'len':len(c)})
json.dump(manifest,open('/workspace/solidcraft-docs-uk/manifest.json','w'),indent=0)
print(len(files),'files',len(manifest),'chunks', 'max',max(m['len'] for m in manifest))
