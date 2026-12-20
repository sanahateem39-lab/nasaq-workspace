import re
t=open('src/App.vue',encoding='utf-8').read()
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
print('fixed!')
