import re
t=open('src/App.vue').read()
t=re.sub(r'<button[^>]*doDelete.*?</button>', '', t)
t=t.replace('</button>خروج</button>', '</button>')
t=t.replace('</button>خروج</button>', '</button>')
# نضيف زر واحد نظيف بعد زر الخروج
t=t.replace('@click="doLogout">خروج</button>', '@click="doLogout">خروج</button><button class="btn-add" style="background:#000" @click="doDelete">حذف حسابي</button>')
open('src/App.vue','w').write(t)
print('cleaned')