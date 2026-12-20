t=open('src/App.vue').read()
t=t.replace('@click="doLogout"', '@click="doLogout"')
# نضيف زر الحذف بعد زر الخروج
t=t.replace('doLogout">', 'doLogout">خروج</button><button class="btn-add" style="background:#000" @click="doDelete">🗑️ حذف حسابي</button><button style="display:none"')
open('src/App.vue','w').write(t)
print('done6')
