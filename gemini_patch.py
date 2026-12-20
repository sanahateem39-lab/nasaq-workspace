t=open('src/App.vue').read()
t=t.replace("let ans='';", "let ans='';\n  try{ const r=await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key='+import.meta.env.VITE_GEMINI_KEY,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({contents:[{parts:[{text:q}]}]})}); const j=await r.json(); ans=j.candidates?.[0]?.content?.parts?.[0]?.text || ''; if(ans){ aiMsgs.value.push({from:'ai',text:ans}); return; } }catch(e){}")
open('src/App.vue','w').write(t)
print('gemini connected')
