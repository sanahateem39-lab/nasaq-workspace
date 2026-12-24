<template>
  <div :dir="lang==='ar' ? 'rtl' : 'ltr'" class="app" :class="{dark: dark}">
    <header class="header">
      <div class="logo">نَسَق <span>Nasaq</span></div>
      <nav v-if="user">
        <a href="#" @click.prevent="page='home'" :class="{active:page==='home'}">{{ lang==='ar' ? 'الرئيسية' : 'Home' }}</a>
<a href="#" @click.prevent="page='admin'" :class="{active:page==='admin'}">{{ lang==='ar' ? 'الادمن' : 'Admin' }}</a>
        <a href="#" @click.prevent="page='tasks'" :class="{active:page==='tasks'}">{{ lang==='ar' ? 'مهامي' : 'Tasks' }}</a>
        <a href="#" @click.prevent="page='projects'" :class="{active:page==='projects'}">{{ lang==='ar' ? 'مشاريعي' : 'Projects' }}</a>
        <a href="#" @click.prevent="page='notes'" :class="{active:page==='notes'}">{{ lang==='ar' ? 'ملاحظاتي' : 'Notes' }}</a>
        <a href="#" @click.prevent="page='settings'" :class="{active:page==='settings'}">{{ lang==='ar' ? 'الإعدادات' : 'Settings' }}</a>
      </nav>
      <div class="top-btns">
        <button class="moon" @click="dark=!dark">{{ dark ? '☀️' : '🌙' }}</button>
        <button class="lang" @click="lang = lang==='ar' ? 'en' : 'ar'">{{ lang==='ar' ? 'العربية ⌄' : 'English ⌄' }}</button>
        <button v-if="user" class="avatar" @click="page='settings'">{{ user.slice(0,1) }}</button>
      </div>
    </header>

    <main v-if="page==='login'" class="main">
      <div class="box" style="text-align:center">
        <h1>{{ lang==='ar' ? 'أهلاً فيك في نَسَق ✦' : 'Welcome to Nasaq ✦' }}</h1>
        <p class="sub">{{ authMode==='login' ? (lang==='ar' ? 'سجلي دخولك عشان تفوتي على حسابك' : 'Login to your account') : (lang==='ar' ? 'اعملي حساب جديد' : 'Create new account') }}</p>

        <div class="tabs">
          <button :class="{active: authMode==='login'}" @click="authMode='login'; loginError=''">{{ lang==='ar' ? 'تسجيل دخول' : 'Login' }}</button>
          <button :class="{active: authMode==='signup'}" @click="authMode='signup'; loginError=''">{{ lang==='ar' ? 'إنشاء حساب' : 'Create Account' }}</button>
        </div>

        <input v-model="name" :placeholder="lang==='ar' ? 'اكتبي اسمك...' : 'Your name...'" class="inp" />
        <input v-model="email" :placeholder="lang==='ar' ? 'ايميلك...' : 'Your email...'" class="inp" />
        <input v-model="password" type="password" :placeholder="lang==='ar' ? 'كلمة السر...' : 'Password...'" class="inp" />
        <input v-if="authMode==='signup'" v-model="confirmPass2" type="password" :placeholder="lang==='ar' ? 'أكدي كلمة السر...' : 'Confirm password...'" class="inp" />

        <button v-if="authMode==='login'" class="btn-add full" @click="doLogin">{{ lang==='ar' ? 'دخول ←' : 'Login →' }}</button>
        <button v-if="authMode==='signup'" class="btn-add full" style="background:#059669" @click="doSignup">{{ lang==='ar' ? 'إنشاء حساب ←' : 'Create Account →' }}</button>

        <p style="margin-top:12px;font-size:13px;color:#888" v-if="authMode==='login'">{{ lang==='ar' ? 'ما عندك حساب؟' : 'No account?' }} <a href="#" @click.prevent="authMode='signup'" style="color:#7c3aed;font-weight:bold">{{ lang==='ar' ? 'إنشاء حساب' : 'Create one' }}</a></p>
        <p style="margin-top:12px;font-size:13px;color:#888" v-if="authMode==='signup'">{{ lang==='ar' ? 'عندك حساب؟' : 'Have account?' }} <a href="#" @click.prevent="authMode='login'" style="color:#7c3aed;font-weight:bold">{{ lang==='ar' ? 'تسجيل دخول' : 'Login' }}</a></p>
        <p class="sub" style="margin-top:10px;color:#ef4444" v-if="loginError">{{ loginError }}</p>
      </div>
    </main>

    <main v-if="page==='home'" class="hero">
      <span class="badge">✦ Nasaq</span>
      <h1>{{ lang==='ar' ? 'نظّم حياتك' : 'Organize your life' }}<br>{{ lang==='ar' ? 'مع' : 'with' }} <span class="purple">نَسَق</span></h1>
      <p>{{ lang==='ar' ? 'مهام، ملاحظات، مشاريع - كلهم في مكان واحد.' : 'Tasks, notes, projects - all in one place.' }}</p>
      <div class="buttons">
        <button class="btn-add" @click="page='tasks'">{{ lang==='ar' ? 'روحي لمهامي ←' : 'Go to Tasks →' }}</button>
        <button class="btn-sec" @click="page='settings'">{{ lang==='ar' ? 'الإعدادات' : 'Settings' }}</button>
      </div>
      <div class="cards">
        <div class="card" @click="page='tasks'"><div class="icon">✓</div><h3>{{ lang==='ar' ? 'مهامي' : 'Tasks' }}</h3><p>{{ tasks.length }} {{ lang==='ar' ? 'مهمة' : 'tasks' }}</p></div>
        <div class="card" @click="page='projects'"><div class="icon purple-bg">◈</div><h3>{{ lang==='ar' ? 'مشاريعي' : 'Projects' }}</h3><p>{{ projects.length }} {{ lang==='ar' ? 'مشروع' : 'projects' }}</p></div>
        <div class="card" @click="page='notes'"><div class="icon orange-bg">✎</div><h3>{{ lang==='ar' ? 'ملاحظاتي' : 'Notes' }}</h3><p>{{ notes.length }} {{ lang==='ar' ? 'ملاحظة' : 'notes' }}</p></div>
        <div class="card" @click="dark=!dark"><div class="icon">🌙</div><h3>{{ dark ? '☀️ نهاري' : '🌙 ليلي' }}</h3><p>{{ lang==='ar' ? 'جربيه هلا!' : 'Try it!' }}</p></div>
      </div>
    </main>

<main v-if="page==='admin'" class="main"><AdminDashboard :tasks="tasks" :projects="projects" :notes="notes" /></main>
    <main v-if="page==='tasks'" class="main">
      <h1>{{ lang==='ar' ? 'مهامي' : 'My Tasks' }}</h1>
      <p class="sub">{{ lang==='ar' ? 'أهلاً' : 'Hi' }} {{ user }} ✨</p>
      <div class="box">
        <div class="add-row">
          <input v-model="newTask" @keyup.enter="addTask" :placeholder="lang==='ar' ? 'أضف مهمة جديدة...' : 'Add new task...'" />
          <select v-model="newTaskPrio"><option value="low">Low</option><option value="medium">Medium</option><option value="high">High</option></select><input type="date" v-model="newTaskDate" /><button type="button" class="btn-add" @click="addTask">+ {{ lang==='ar' ? 'إضافة' : 'Add' }}</button>
        </div>
        <div v-if="!tasks.length" class="empty"><div class="empty-icon">📋</div><b>{{ lang==='ar' ? 'لا يوجد مهام بعد' : 'No tasks yet' }}</b></div>
        <div v-for="(t,i) in tasks" :key="i" class="task" :class="{done:t.done}">
          <input type="checkbox" :checked="t.done" @change="t.done=!t.done" />
          <span class="task-text">{{ t.text }}</span>
          <button class="del" @click="tasks.splice(i,1)">🗑️</button>
        </div>
      </div>
    </main>

    <main v-if="page==='projects'" class="main">
      <h1>{{ lang==='ar' ? 'مشاريعي' : 'Projects' }}</h1>
      <div class="box"><div class="add-row"><input v-model="newProj" :placeholder="lang==='ar' ? 'اسم مشروع جديد...' : 'New project...'" /><select v-model="newProjPrio"><option value="low">Low</option><option value="medium">Medium</option><option value="high">High</option></select><input type="date" v-model="newProjDate" /><button class="btn-add" @click="addProj">+ {{ lang==='ar' ? 'إضافة' : 'Add' }}</button></div>
      <div v-for="(p,i) in projects" :key="i" class="task"><b>{{ p.name }} <small v-if="p.prio">[{{p.prio}}]</small> <small v-if="p.date">{{p.date}}</small></b><button class="del" @click="projects.splice(i,1)">🗑️</button></div></div>
    </main>

    <main v-if="page==='notes'" class="main">
      <h1>{{ lang==='ar' ? 'ملاحظاتي' : 'Notes' }}</h1>
      <div class="box"><textarea v-model="newNote" :placeholder="lang==='ar' ? 'اكتبي ملاحظة...' : 'Write a note...'"></textarea><select v-model="newNotePrio"><option value="low">Low</option><option value="medium">Medium</option><option value="high">High</option></select><input type="date" v-model="newNoteDate" /><button class="btn-add full" @click="addNote">+ {{ lang==='ar' ? 'حفظ الملاحظة' : 'Save Note' }}</button>
      <div v-for="(n,i) in notes" :key="i" class="task"><span>{{ n }}</span><button class="del" @click="notes.splice(i,1)">🗑️</button></div></div>
    </main>

    <main v-if="page==='settings'" class="main">
      <h1>{{ lang==='ar' ? 'الإعدادات' : 'Settings' }}</h1>
      <p class="sub">{{ user }}</p>
      <div class="box">
        <h3>{{ lang==='ar' ? '🔑 تغيير كلمة السر' : '🔑 Change Password' }}</h3>
        <input v-model="oldPass" type="password" :placeholder="lang==='ar' ? 'كلمة السر القديمة' : 'Old password'" class="inp" />
        <input v-model="newPass" type="password" :placeholder="lang==='ar' ? 'كلمة السر الجديدة' : 'New password'" class="inp" />
        <input v-model="confirmPass" type="password" :placeholder="lang==='ar' ? 'أكدي الجديدة' : 'Confirm new'" class="inp" />
        <button class="btn-add full" @click="changePass">{{ lang==='ar' ? 'حفظ كلمة السر الجديدة' : 'Save New Password' }}</button>
        <hr style="margin:15px 0;opacity:.2" />
        <h3>{{ lang==='ar' ? '🌙 المظهر واللغة' : '🌙 Appearance & Language' }}</h3>
        <div style="display:flex;gap:10px;margin-top:10px;flex-wrap:wrap">
          <button class="btn-add" @click="dark=!dark">{{ dark ? '☀️ ' + (lang==='ar' ? 'نهاري' : 'Light') : '🌙 ' + (lang==='ar' ? 'ليلي' : 'Dark') }}</button>
          <button class="btn-sec" @click="lang = lang==='ar' ? 'en' : 'ar'">{{ lang==='ar' ? 'English' : 'العربية' }}</button>
        </div>
        <br>
        <button class="btn-add" style="background:#ef4444" @click="doLogout">{{ lang==='ar' ? 'تسجيل خروج' : 'Logout' }}</button>
      </div>
    </main>
  </div>
<AiChat />
</template>
<script setup>
import { ref, onMounted, watch } from 'vue'
import AdminDashboard from './components/AdminDashboard.vue'
import AiChat from './components/AiChat.vue'
const page = ref('login')
const dark = ref(false)
const lang = ref('ar')
const authMode = ref('login')
const user = ref(''); const name = ref(''); const email = ref(''); const password = ref(''); const confirmPass2 = ref('')
const savedUser = ref(''); const savedPass = ref(''); const savedEmail = ref('')
const loginError = ref('')
const oldPass = ref(''); const newPass = ref(''); const confirmPass = ref('')
const newTask = ref(''); const tasks = ref([]); const newTaskPrio = ref('medium'); const newTaskDate = ref('')
const newNote = ref(''); const notes = ref([]); const newNotePrio = ref('medium'); const newNoteDate = ref('')
const newProj = ref(''); const projects = ref([]); const newProjPrio = ref('medium'); const newProjDate = ref('')
async function doSignup(){
if(!name.value||!email.value||!password.value){ loginError.value='عبي كل الخانات'; return }
if(password.value!==confirmPass2.value){ loginError.value='كلمة السر مش متطابقة'; return }
try{
const r=await fetch('/api/signup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:name.value,email:email.value,password:password.value})})
const d=await r.json()
if(!r.ok){ loginError.value=d.error; return }
user.value=d.user.name; page.value='home'; loginError.value=''
localStorage.setItem('nasq_loggedIn','1'); localStorage.setItem('nasq_savedUser',d.user.name)
}catch(e){ loginError.value='الباك اند مش شغال' }
}
async function doLogin(){
if(!email.value||!password.value){ loginError.value='عبي الايميل وكلمة السر'; return }
try{
const r=await fetch('/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:email.value,password:password.value})})
const d=await r.json()
if(!r.ok){ loginError.value=d.error; return }
user.value=d.user.name; page.value='home'; loginError.value=''
localStorage.setItem('nasq_loggedIn','1'); localStorage.setItem('nasq_savedUser',d.user.name)
}catch(e){ loginError.value='الباك اند مش شغال' }
}
watch(tasks,(v)=>{try{localStorage.setItem('nasaq_tasks',JSON.stringify(v));}catch(e){}},{deep:true});
watch(projects,(v)=>{try{localStorage.setItem('nasaq_projects',JSON.stringify(v));}catch(e){}},{deep:true});
watch(notes,(v)=>{try{localStorage.setItem('nasaq_notes',JSON.stringify(v));}catch(e){}},{deep:true});
onMounted(()=>{
try{const t=JSON.parse(localStorage.getItem('nasaq_tasks')||'[]');if(t.length)tasks.value=t;}catch(e){}
try{const pr=JSON.parse(localStorage.getItem('nasaq_projects')||'[]');if(pr.length)projects.value=pr;}catch(e){}
try{const nn=JSON.parse(localStorage.getItem('nasaq_notes')||'[]');if(nn.length)notes.value=nn;}catch(e){}

  const su = localStorage.getItem('nasq_savedUser')
  if(su){ savedUser.value=su; savedPass.value=localStorage.getItem('nasq_savedPass')||''; savedEmail.value=localStorage.getItem('nasq_savedEmail')||'' }
  if(localStorage.getItem('nasq_loggedIn')==='1' && su){ user.value=su; page.value='home' }
})
function doLogout(){ user.value=''; name.value=''; email.value=''; password.value=''; authMode.value='login'; page.value='login' }
function changePass(){
  if(oldPass.value !== savedPass.value){ alert(lang.value==='ar' ? 'كلمة السر القديمة غلط' : 'Old password wrong'); return }
  if(!newPass.value){ alert('...'); return }
  if(newPass.value !== confirmPass.value){ alert(lang.value==='ar' ? 'التأكيد مش مطابق' : 'Not matching'); return }
  savedPass.value = newPass.value; oldPass.value=''; newPass.value=''; confirmPass.value=''; alert(lang.value==='ar' ? 'تم تغيير كلمة السر ✅' : 'Password changed ✅')
}
function addTask(){ const v=newTask.value.trim(); if(!v){ alert(lang.value==='ar' ? 'اكتبي المهمة أولاً' : 'Write task first'); return } tasks.value.unshift({text:v,done:false,prio:newTaskPrio.value,date:newTaskDate.value}); newTask.value='' }
function addNote(){ if(!newNote.value.trim()) return; notes.value.unshift({text:newNote.value.trim(),prio:newNotePrio.value,date:newNoteDate.value}); newNote.value='' }
function addProj(){ if(!newProj.value.trim()) return; projects.value.unshift({name:newProj.value.trim()}); newProj.value='' }
</script>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:sans-serif}
.app{background:#fafafa;min-height:100vh}.app.dark{background:#1a1a2e;color:white}.app.dark .header,.app.dark .box,.app.dark .card{background:#2d2d44;color:white}.app.dark nav a{color:#ddd}
.header{display:flex;justify-content:space-between;align-items:center;padding:12px 24px;background:white;border-bottom:1px solid #eee;flex-wrap:wrap;gap:10px}
.logo{font-size:22px;font-weight:900}.logo span{font-size:13px;color:#999;font-weight:400}
nav{display:flex;gap:20px}nav a{text-decoration:none;color:#666;font-size:14px;padding:6px 4px}nav a.active{color:#7c3aed;border-bottom:2px solid #7c3aed}
.top-btns{display:flex;gap:8px;align-items:center}.avatar{background:#e9d5ff;width:34px;height:34px;border-radius:50%;border:none;font-weight:bold}.lang{background:white;border:1px solid #ddd;padding:7px 12px;border-radius:20px;cursor:pointer}.moon{background:white;border:1px solid #ddd;border-radius:50%;width:36px;height:36px;cursor:pointer;font-size:17px}.app.dark .lang,.app.dark .moon{background:#3a3a55;color:white;border-color:#444}
.hero{text-align:center;padding:40px 20px}.badge{background:#fae8ff;color:#a21caf;padding:6px 14px;border-radius:20px;font-size:13px}.hero h1{font-size:48px;line-height:1.2;margin:20px 0}.purple{color:#7c3aed}.buttons{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.btn-add{background:#7c3aed;color:white;border:none;padding:12px 20px;border-radius:12px;cursor:pointer;font-size:15px}.btn-sec{background:white;border:1px solid #ddd;padding:12px 20px;border-radius:12px;cursor:pointer}.full{width:100%;margin-top:10px}
.cards{display:flex;gap:15px;justify-content:center;margin-top:40px;flex-wrap:wrap}.card{background:white;padding:22px;border-radius:18px;width:200px;text-align:right;box-shadow:0 5px 20px rgba(0,0,0,.05);cursor:pointer}.card .icon{width:40px;height:40px;background:#dcfce7;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:20px;margin-bottom:12px}.purple-bg{background:#fae8ff!important}.orange-bg{background:#ffedd5!important}
.main{max-width:750px;margin:0 auto;padding:24px 16px}.main h1{font-size:28px}.sub{color:#888;margin:8px 0 20px}
.box{background:white;border-radius:16px;padding:20px;box-shadow:0 2px 10px rgba(0,0,0,.04)}
.add-row{display:flex;gap:10px}.add-row input,.inp{flex:1;padding:12px;border:1px solid #ddd;border-radius:12px;font-size:15px;width:100%;margin:6px 0}
.empty{text-align:center;padding:30px 0;color:#888}.empty-icon{font-size:40px;margin-bottom:10px}
.task{display:flex;align-items:center;gap:10px;background:#fafafa;padding:12px;border-radius:12px;margin-top:10px}.app.dark .task{background:#3a3a55}.task-text{flex:1}.task.done .task-text{text-decoration:line-through;opacity:.5}.del{background:none;border:none;cursor:pointer;font-size:18px}
textarea{width:100%;height:80px;padding:12px;border:1px solid #ddd;border-radius:12px}
.tabs{display:flex;background:#f0f0f0;border-radius:12px;padding:4px;margin:15px 0}.tabs button{flex:1;border:none;background:transparent;padding:10px;border-radius:9px;cursor:pointer;font-weight:bold}.tabs button.active{background:white;box-shadow:0 2px 8px rgba(0,0,0,.1);color:#7c3aed}.app.dark .tabs{background:#3a3a55}.app.dark .tabs button.active{background:#1a1a2e;color:white}
</style>
