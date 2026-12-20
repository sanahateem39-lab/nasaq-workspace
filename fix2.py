t=open('src/App.vue',encoding='utf-8').read()
parts=t.split('<script>')
head=parts[0]
rest='<script>'.join(parts[1:])
# امسح اي كود دالة من التمبليت
bad=['function addTask','function addProject','function addNote','if(!newTask','tasks.value.push','localStorage.setItem','newTask.value','if(!newProj','projects.value.push','newProj.value','if(!newNote','notes.value.push','newNote.value','...']
lines=head.split('\n')
head='\n'.join([l for l in lines if not any(b in l for b in bad)])
# امسح كل الدوال من السكربت
import re
def del_func(txt,name):
    out=[]
    skip=False
    for l in txt.split('\n'):
        if l.strip().startswith('function '+name):
            skip=True
            continue
        if skip:
            if l.strip()=='}':
                skip=False
            continue
        out.append(l)
    return '\n'.join(out)
rest=del_func(rest,'addTask')
rest=del_func(rest,'addProject')
rest=del_func(rest,'addNote')
t=head+'<script>'+rest
# امسح بقايا ... واسطر مكسورة
t=t.replace('...','')
funcs="""function addTask(){
if(!newTask.value.trim()) return;
tasks.value.push({id:Date.now(), text:newTask.value.trim(), priority:newTaskPriority.value, date:newTaskDate.value, done:false});
newTask.value=''; newTaskDate.value='';
localStorage.setItem('nasaq_tasks', JSON.stringify(tasks.value));
}
function addProject(){
if(!newProj.value.trim()) return;
projects.value.push({id:Date.now(), name:newProj.value.trim(), progress:0, total:0, done:0});
newProj.value='';
localStorage.setItem('nasaq_projects', JSON.stringify(projects.value));
}
function addNote(){
if(!newNote.value.trim()) return;
notes.value.push({id:Date.now(), text:newNote.value.trim(), date:new Date().toLocaleDateString()});
newNote.value='';
localStorage.setItem('nasaq_notes', JSON.stringify(notes.value));
}
"""
t=t.replace('</script>', funcs+'</script>')
open('src/App.vue','w',encoding='utf-8').write(t)
print('fixed2!')
