<template>
  <div dir="rtl" class="app" :class="{dark: dark}">
    <header class="header">
      <div class="logo">نَسَق <span>✦</span></div>
      <nav><a href="#" @click.prevent="page='home'">الرئيسية</a><a href="#" @click.prevent="page='tasks'">مهامي</a><a href="#" @click.prevent="page='notes'">ملاحظاتي</a><a href="#" @click.prevent="page='projects'">مشاريعي</a><a href="#" @click.prevent="page='about'">من نحن</a></nav>
      <div class="top-btns">
        <button @click="toggleDark" class="moon">{{ dark ? '☀️' : '🌙' }}</button><button @click="lang=lang=='ar'?'en':'ar'" class="moon">{{ lang=='ar'?'EN':'عربي' }}</button>


        <button class="btn" @click="page='login'">{{ user ? user : 'دخول' }}</button>
      </div>
    </header>

    <main v-if="page==='home'" class="hero">
      <span class="badge">✦ النسخة4.0 - بتحفظ بدون إنترنت!</span>
      <h1>نظّم حياتك<br>مع <span class="purple">نَسَق</span></h1>
      <p>مهام، ملاحظات، مشاريع- محفوظة على جوالك للأبد💾</p>
      <div class="buttons">
        <button class="btn-primary" @click="page='tasks'">ابدأ الآن مجاناً←</button>
        <button class="btn-secondary" @click="page='about'">من نحن؟</button>
      </div>
      <div class="cards">
        <div class="card" @click="page='tasks'"><div class="icon">✓</div><h3>مهامي</h3><p>نظّم يومك</p><span class="tag green">{{ tasks.length }} مهمة</span></div>
        <div class="card" @click="page='projects'"><div class="icon purple-bg">◈</div><h3>مشاريعي</h3><p>تابع تقدمك</p><span class="tag">{{ projects.length }} مشروع</span></div>
        <div class="card" @click="page='notes'"><div class="icon orange-bg">✎</div><h3>ملاحظاتي</h3><p>دوّن أفكارك</p><span class="tag">{{ notes.length }} ملاحظة</span></div>
        <div class="card" @click="toggleDark"><div class="icon">🌙</div><h3>وضع ليلي</h3><p>جربيه هلا!</p><span class="tag">{{ dark ? 'شغال ☀️' : 'اضغطي للتجربة' }}</span></div>
      </div>
    </main>

    <main v-if="page==='login'" class="box">
      <h2>أهلاً فيك في نَسَق ✦</h2>
      <div v-if="!user">
        <input v-model="name" placeholder="اكتبي اسمك..." />
        <input v-model="email" placeholder="ايميلك..." />
        <button class="btn-primary full" @click="doLogin">دخول ←</button>
      </div>
      <div v-else><p>أهلاً {{ user }}! انتي مسجلة دخول 🎉</p><button class="btn-secondary" @click="doLogout">تسجيل خروج</button></div>
      <button class="btn-secondary" @click="page='home'">← رجوع</button>
    </main>

    <main v-if="page==='tasks'" class="box">
      <h2>مهامي اليوم ✓</h2>
      <div class="add-row"><input v-model="newTask" @keyup.enter="addTask" placeholder="مهمة جديدة..." /><button class="btn-primary" @click="addTask">+ أضف</button></div>
      <div v-for="(t,i) in tasks" :key="i" class="task" :class="{done:t.done}"><span @click="toggleTask(i)">{{ t.done?'✅':'☐' }} {{ t.text }}</span><button @click="delTask(i)">🗑️</button></div>
      <p v-if="!tasks.length">لا يوجد مهام بعد 👆</p>
      <button class="btn-secondary" @click="page='home'">← رجوع</button>
    </main>

    <main v-if="page==='notes'" class="box">
      <h2>ملاحظاتي ✎</h2>
      <textarea v-model="newNote" placeholder="اكتبي ملاحظة جديدة هنا..."></textarea>
      <button class="btn-primary full" @click="addNote">+ حفظ الملاحظة</button>
      <div v-for="(n,i) in notes" :key="i" class="note"><p>{{ n }}</p><button @click="delNote(i)">🗑️ حذف</button></div>
      <p v-if="!notes.length">لسا ما عندك ملاحظات</p>
      <button class="btn-secondary" @click="page='home'">← رجوع</button>
    </main>

    <main v-if="page==='projects'" class="box">
      <h2>مشاريعي ◈</h2>
      <div class="add-row"><input v-model="newProj" placeholder="اسم مشروع جديد..." /><button class="btn-primary" @click="addProj">+ أضف</button></div>
      <div v-for="(p,i) in projects" :key="i" class="proj">
        <div class="proj-top"><b>{{ p.name }}</b><button @click="delProj(i)">🗑️</button></div>
        <div class="progress"><div class="bar" :style="{width: p.p+'%'}"></div></div>
        <p>{{ p.p }}% مكتمل - <a href="#" @click.prevent="addProgress(i)">+10% تقدم</a></p>
      </div>
      <button class="btn-secondary" @click="page='home'">← رجوع</button>
    </main>

    <main v-if="page==='about'" class="box">
      <h2>من نحن؟ ✦</h2>
      <p style="line-height:1.8">نَسَق هي منصة عربية بسيطة وجميلة لتنظيم حياتك.<br><br>عملتها <b>{{ user || 'سنا' }}</b> عشان كل شخص يقدر ينظم مهامه، مشاريعه، وملاحظاته في مكان واحد بدون تعقيد.<br><br>كل بياناتك محفوظة على جهازك، بتشتغل بدون إنترنت 💾</p>
      <button class="btn-primary" @click="page='tasks'">جربي نَسَق هلا ←</button><br><br>
      <button class="btn-secondary" @click="page='home'">← رجوع</button>
    </main>
  </div>
</template>
<script setup>
import { ref } from 'vue'
const page = ref('home')
const name = ref(''); const email = ref('')
const newTask = ref(''); const newNote = ref(''); const newProj = ref('')
function load(key, def){ try{ const v = localStorage.getItem('nasaq_'+key); return v ? JSON.parse(v) : def }catch(e){ return def } }
function save(key, val){ localStorage.setItem('nasaq_'+key, JSON.stringify(val)) }
const dark = ref(load('dark', false))
const user = ref(load('user', ''))
const tasks = ref(load('tasks', [{text:'أذاكر ساعة',done:false},{text:'أخلص مشروع نَسَق',done:false}]))
const notes = ref(load('notes', ['فكرة: أضيف صفحة إعدادات','أذاكر Vue كل يوم']))
const projects = ref(load('projects', [{name:'موقع نَسَق',p:75},{name:'مشروع الجامعة',p:40}]))
function toggleDark(){ dark.value=!dark.value; save('dark', dark.value) }
function doLogin(){ if(!name.value){alert('اكتبي اسمك أولاً');return} user.value=name.value; save('user', user.value); page.value='home' }
function doLogout(){ user.value=''; save('user',''); page.value='home' }
function addTask(){ if(!newTask.value) return; tasks.value.push({text:newTask.value,done:false}); newTask.value=''; save('tasks', tasks.value) }
function toggleTask(i){ tasks.value[i].done=!tasks.value[i].done; save('tasks', tasks.value) }
function delTask(i){ tasks.value.splice(i,1); save('tasks', tasks.value) }
function addNote(){ if(!newNote.value) return; notes.value.push(newNote.value); newNote.value=''; save('notes', notes.value) }
function delNote(i){ notes.value.splice(i,1); save('notes', notes.value) }
function addProj(){ if(!newProj.value) return; projects.value.push({name:newProj.value,p:0}); newProj.value=''; save('projects', projects.value) }
function delProj(i){ projects.value.splice(i,1); save('projects', projects.value) }
function addProgress(i){ projects.value[i].p=Math.min(100, projects.value[i].p+10); save('projects', projects.value) }
</script>
<style>
*{margin:0;padding:0;box-sizing:border-box;font-family:sans-serif}
.app{background:linear-gradient(180deg,#fdf2ff,#f0f9ff);min-height:100vh;color:#1a1a2e}
.app.dark{background:#1a1a2e;color:white}.app.dark .header,.app.dark .card,.app.dark .box{background:#2d2d44;color:white}.app.dark nav a{color:#ddd}
.header{display:flex;justify-content:space-between;align-items:center;padding:20px 30px;background:white;flex-wrap:wrap;gap:10px}
.logo{font-size:28px;font-weight:900}.logo span{color:#d946ef}
nav{display:flex;gap:15px;flex-wrap:wrap}nav a{text-decoration:none;color:#555;cursor:pointer;font-size:14px}
.top-btns{display:flex;gap:8px}.moon{background:white;border:1px solid #ddd;border-radius:50%;width:38px;height:38px;cursor:pointer;font-size:18px}
.btn{background:#1a1a2e;color:white;border:none;padding:10px 20px;border-radius:20px;cursor:pointer}
.hero{text-align:center;padding:40px 20px}.badge{background:#fae8ff;color:#a21caf;padding:6px 14px;border-radius:20px;font-size:13px}
.hero h1{font-size:48px;line-height:1.2;margin:20px 0}.purple{color:#d946ef}.hero p{color:#666;margin-bottom:20px}
.buttons{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.btn-primary{background:linear-gradient(90deg,#d946ef,#7c3aed);color:white;border:none;padding:13px 25px;border-radius:25px;font-size:16px;cursor:pointer}
.btn-secondary{background:white;border:1px solid #ddd;padding:12px 22px;border-radius:25px;cursor:pointer;margin:5px}.app.dark .btn-secondary{background:#3a3a55;color:white}
.cards{display:flex;gap:15px;justify-content:center;margin-top:40px;flex-wrap:wrap}
.card{background:white;padding:22px;border-radius:18px;width:200px;text-align:right;box-shadow:0 5px 20px rgba(0,0,0,.05);cursor:pointer}
.card .icon{width:40px;height:40px;background:#dcfce7;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:20px;margin-bottom:12px}
.purple-bg{background:#fae8ff!important}.orange-bg{background:#ffedd5!important}
.card h3{margin-bottom:5px}.card p{font-size:13px;color:#888;margin-bottom:10px}.tag{background:#f0f0f0;padding:4px 10px;border-radius:10px;font-size:12px}.green{background:#dcfce7}
.box{max-width:520px;margin:40px auto;background:white;padding:28px;border-radius:20px;text-align:center;box-shadow:0 10px 30px rgba(0,0,0,.08)}
.box h2{margin-bottom:15px}.box input,.box textarea{width:100%;padding:13px;border:1px solid #ddd;border-radius:12px;margin:8px 0;font-size:16px}.box textarea{height:90px}
.full{width:100%;margin-top:10px}.add-row{display:flex;gap:8px}.add-row input{flex:1}
.task{display:flex;justify-content:space-between;align-items:center;background:#f8f7ff;padding:12px 15px;border-radius:12px;margin:8px 0;cursor:pointer}.task.done{opacity:.6;text-decoration:line-through}.task button,.note button,.proj-top button{background:none;border:none;font-size:18px;cursor:pointer}
.note{background:#fffbeb;padding:14px;border-radius:12px;margin:10px 0;text-align:right;display:flex;justify-content:space-between;gap:10px}.app.dark .note{background:#3a3a55}
.proj{text-align:right;margin:15px 0}.proj-top{display:flex;justify-content:space-between}.progress{background:#eee;height:10px;border-radius:10px;overflow:hidden;margin:8px 0}.bar{background:#d946ef;height:100%}

header{display:flex!important;justify-content:space-between!important;align-items:center!important;flex-wrap:nowrap!important;gap:8px!important;padding:10px 12px!important}
header nav{display:flex!important;gap:10px!important;flex-wrap:nowrap!important;overflow-x:auto!important;white-space:nowrap!important}
header nav a,header nav button{white-space:nowrap!important;font-size:14px!important}
</style> 
