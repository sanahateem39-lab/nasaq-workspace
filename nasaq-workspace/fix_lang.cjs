const fs=require('fs');
let s=fs.readFileSync("src/App.vue","utf8");
s=s.replace("import { ref } from 'vue'", "import { ref, computed } from 'vue'\nconst lang = ref('ar')\nconst dict = { ar:{ tasks:'مهامي اليومية', notes:'ملاحظات', projects:'مشاريعي', saveNote:'حفظ الملاحظة', newNote:'اكتب ملاحظة جديدة...', newTask:'مهمة جديدة...', noTasks:'لا يوجد مهام 👆', newProject:'مشروع جديد', langBtn:'English' }, en:{ tasks:'My Daily Tasks', notes:'Notes', projects:'My Projects', saveNote:'Save Note', newNote:'Write a new note...', newTask:'New task...', noTasks:'No tasks yet 👆', newProject:'New Project', langBtn:'عربي' } }\nconst t = computed(()=> dict[lang.value])\nconst toggleLang = ()=> lang.value = lang.value==='ar'?'en':'ar'");
s=s.replace("<header", "<header><button @click=\"toggleLang\" style=\"position:absolute;left:12px;top:12px;padding:6px 12px;border-radius:20px;border:1px solid #ddd;background:white;cursor:pointer\">{{ t.langBtn }}</button><header", 1);
[["مهامي اليومية","{{ t.tasks }}"],["مهمة جديدة...","{{ t.newTask }}"],["لا يوجد مهام","{{ t.noTasks }}"],["حفظ الملاحظة","{{ t.saveNote }}"],["اكتب ملاحظة جديدة","{{ t.newNote }}"],["مشروع جديد","{{ t.newProject }}"]].forEach(([a,b])=> s=s.split(a).join(b));
fs.writeFileSync("src/App.vue", s);
console.log("DONE - تم!");
