<template>
<div>
<button @click="open = !open" class="ai-btn">AI Chat</button>
<div v-if="open" class="ai-box">
<div class="ai-header"><span>AI Assistant</span><button @click="open = false" class="close">x</button></div>
<div class="ai-msgs"><div v-for="(m,i) in msgs" :key="i" :class="m.role">{{ m.text }}</div><div v-if="loading" class="ai">Thinking...</div></div>
<div class="ai-input"><input v-model="q" @keyup.enter="send" placeholder="Ask anything..." /><button @click="send">Send</button></div>
</div>
</div>
</template>
<script setup>
import { ref } from 'vue'
const open = ref(false)
const q = ref('')
const loading = ref(false)
const msgs = ref([{ role: 'ai', text: 'Hello! Ask me anything.' }])
async function send() {
if (!q.value.trim() || loading.value) return
const question = q.value
msgs.value.push({ role: 'user', text: question })
q.value = ''
loading.value = true
try {
const key = import.meta.env.VITE_GEMINI_API_KEY
const res = await fetch('https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key=' + key, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ contents: msgs.value.map(m=>({role:m.role==='ai'?'model':'user',parts:[{text:m.text}]})) }) })
const data = await res.json()
const reply = data.candidates?.[0]?.content?.parts?.[0]?.text || (data.error?.message || 'No answer, try again.')
msgs.value.push({ role: 'ai', text: reply })
} catch (e) { msgs.value.push({ role: 'ai', text: 'Error: check your key and internet.' }) }
loading.value = false
}
</script>
<style scoped>
.ai-btn{position:fixed;bottom:20px;left:20px;z-index:9999;background:#7c3aed;color:#fff;border:none;padding:12px 20px;border-radius:50px;font-weight:bold;cursor:pointer}
.ai-box{position:fixed;bottom:80px;left:20px;z-index:9999;width:350px;max-width:90vw;height:450px;background:#fff;border-radius:16px;box-shadow:0 10px 40px rgba(0,0,0,.2);display:flex;flex-direction:column;overflow:hidden}
.ai-header{background:#7c3aed;color:#fff;padding:14px;display:flex;justify-content:space-between}
.close{background:none;border:none;color:#fff;cursor:pointer}
.ai-msgs{flex:1;overflow-y:auto;padding:12px;display:flex;flex-direction:column;gap:8px;white-space:pre-wrap}
.ai{background:#f3e8ff;padding:10px;border-radius:12px;align-self:flex-start;max-width:85%}
.user{background:#7c3aed;color:#fff;padding:10px;border-radius:12px;align-self:flex-end;max-width:85%}
.ai-input{display:flex;padding:10px;gap:8px;border-top:1px solid #eee}
.ai-input input{flex:1;padding:10px;border:1px solid #ddd;border-radius:20px;outline:none}
.ai-input button{background:#7c3aed;color:#fff;border:none;padding:10px 16px;border-radius:20px;cursor:pointer}
</style>