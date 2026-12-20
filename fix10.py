t=open('src/App.vue').read()
i=t.find('doDelete')
j=t.find('</button>', i)
k=t.find('</div>', j)
# كل شي بين نهاية زر الحذف وبداية </div> بنمسحه
t=t[:j+9]+t[k:]
open('src/App.vue','w').write(t)
print('cleaned10')