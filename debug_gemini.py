t=open('src/App.vue').read()
t=t.replace("}catch(e){}", "}catch(e){ aiMsgs.value.push({from:'ai',text:'خطأ جيميني: '+e.message+' | المفتاح موجود؟ '+(import.meta.env.VITE_GEMINI_KEY?'نعم':'لا')}); return; }")
# ولو جيميني رجع بدون جواب
t=t.replace("|| '';", "|| 'جيميني رجع فاضي - المفتاح غلط او محذوف';")
open('src/App.vue','w').write(t)
print('debug')
