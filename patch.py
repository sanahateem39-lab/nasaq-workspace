import re
t=open('src/App.vue',encoding='utf-8').read()
new_signup="""async function doSignup(){
if(!name.value||!email.value||!password.value){ loginError.value='عبي كل الخانات'; return }
if(password.value!==confirmPass2.value){ loginError.value='كلمة السر مش متطابقة'; return }
try{
const r=await fetch('http://localhost:3000/api/signup',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({name:name.value,email:email.value,password:password.value})})
const d=await r.json()
if(!r.ok){ loginError.value=d.error; return }
user.value=d.user.name; page.value='home'; loginError.value=''
localStorage.setItem('nasq_loggedIn','1'); localStorage.setItem('nasq_savedUser',d.user.name)
}catch(e){ loginError.value='الباك اند مش شغال' }
}"""
new_login="""async function doLogin(){
if(!email.value||!password.value){ loginError.value='عبي الايميل وكلمة السر'; return }
try{
const r=await fetch('http://localhost:3000/api/login',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({email:email.value,password:password.value})})
const d=await r.json()
if(!r.ok){ loginError.value=d.error; return }
user.value=d.user.name; page.value='home'; loginError.value=''
localStorage.setItem('nasq_loggedIn','1'); localStorage.setItem('nasq_savedUser',d.user.name)
}catch(e){ loginError.value='الباك اند مش شغال' }
}"""
t=re.sub(r'function doSignup\(\)\{.*?\n\}',new_signup,t,flags=re.S)
t=re.sub(r'function doLogin\(\)\{.*?\n\}',new_login,t,flags=re.S)
open('src/App.vue','w',encoding='utf-8').write(t)
print('patched')
