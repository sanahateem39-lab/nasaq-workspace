lines=open('src/App.vue',encoding='utf-8').read().splitlines()
out=[]
for l in lines:
    if l.strip()=='urn;':
        continue
    if l.strip()=='}   </div>' or l.strip()=='} </div>':
        l=l.replace('}','',1)
    out.append(l)
open('src/App.vue','w',encoding='utf-8').write('\n'.join(out))
print('fixed3!')
