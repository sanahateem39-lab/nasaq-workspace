import pathlib
p = pathlib.Path("src/App.vue")
s = p.read_text()

# 1. أضف متغير اللغة بعد import
s = s.replace(
"import { ref } from 'vue'",
"import { ref, computed } from 'vue'\nconst lang = ref('ar')\nconst dict = {\n ar: { home:'الرئيسية', tasks:'مهامي اليومية', notes:'ملاحظات', projects:'مشاريعي', add:'أضف', back:'عودة', saveNote:'حفظ الملاحظة', newNote:'اكتب ملاحظة جديدة...', newTask:'مهمة جديدة...', noTasks:'لا يوجد مهام 👆', newProject:'مشروع جديد', langBtn:'English' },\n en: { home:'Home', tasks:'My Daily Tasks', notes:'Notes', projects:'My Projects', add:'Add', back:'Back', saveNote:'Save Note', newNote:'Write a new note...', newTask:'New task...', noTasks:'No tasks yet 👆', newProject:'New Project', langBtn:'عربي' }\n}\nconst t = computed(()=> dict[lang.value])\nconst toggleLang = ()=> lang.value = lang.value==='ar'?'en':'ar'"
)

# 2. أضف زر اللغة بعد <header
s = s.replace("<header", "<header><button @click=\"toggleLang\" style=\"position:absolute;left:12px;top:12px;padding:6px 12px;border-radius:20px;border:1px solid #ddd;background:white;cursor:pointer\">{{ t.langBtn }}</button><header", 1)

# 3. استبدل النصوص الأساسية
replacements = [
  ("مهامي اليومية", "{{ t.tasks }}"),
  ("مهمة جديدة...", "{{ t.newTask }}"),
  ("لا يوجد مهام", "{{ t.noTasks }}"),
  ("ملاحظات", "{{ t.notes }}"),
  ("اكتب ملاحظة جديدة", "{{ t.newNote }}"),
  ("حفظ الملاحظة", "{{ t.saveNote }}"),
  ("مشروع جديد", "{{ t.newProject }}"),
]
for ar, en in replacements:
    s = s.replace(ar, en)

p.write_text(s)
print("DONE - تم!")
PYEOFpython3 fix_lang.py
npm run devcp src/App.vue.bak src/App.vue
