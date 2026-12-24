<template>
  <div class="min-h-screen flex items-center justify-center bg-gradient-to-br from-violet-600 to-fuchsia-500 p-4" dir="rtl">
    <div class="bg-white rounded-3xl shadow-2xl p-8 w-full max-w-md">
      <div class="text-center mb-8">
        <div class="w-16 h-16 bg-violet-600 rounded-2xl flex items-center justify-center text-white text-3xl font-bold mx-auto mb-4">ن</div>
        <h1 class="text-3xl font-bold text-gray-800">أهلاً في نَسَق</h1>
        <p class="text-gray-500 mt-2">سجلي دخولك لتنظيم حياتك</p>
      </div>

      <form @submit.prevent="handleSubmit" class="space-y-4">
        <div>
          <label class="block text-sm font-bold text-gray-700 mb-2">الإيميل</label>
          <input v-model="email" type="email" required placeholder="sana@nasq.com"
            class="w-full border-2 border-gray-200 rounded-xl px-4 py-3 outline-none focus:border-violet-500" />
        </div>
        <div>
          <label class="block text-sm font-bold text-gray-700 mb-2">كلمة السر</label>
          <input v-model="password" type="password" required placeholder="••••••••"
            class="w-full border-2 border-gray-200 rounded-xl px-4 py-3 outline-none focus:border-violet-500" />
        </div>

        <p v-if="error" class="text-red-500 text-sm text-center font-bold">{{ error }}</p>

        <button class="w-full bg-violet-600 hover:bg-violet-700 text-white font-bold py-3 rounded-xl text-lg transition">
          دخول ✨
        </button>
      </form>

      <p class="text-center text-gray-400 text-sm mt-6">
        للتجربة: <span class="font-bold text-violet-600">sana@nasq.com / 123456</span>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'

const router = useRouter()
const email = ref('')
const password = ref('')
const error = ref('')

function login() {
  const users = JSON.parse(localStorage.getItem('nasq_users') || '[]')
  const found = users.find(u => u.email === email.value && u.password === password.value)
  if (found || (email.value === 'sana@nasq.com' && password.value === '123456')) {
    localStorage.setItem('nasq_token', 'logged-in')
    localStorage.setItem('nasq_user', email.value)
    router.push('/')
  } else {
    error.value = 'Account not found, please register first'
  }
}
function register() {
  const users = JSON.parse(localStorage.getItem('nasq_users') || '[]')
  users.push({ email: email.value, password: password.value })
  localStorage.setItem('nasq_users', JSON.stringify(users))
  localStorage.setItem('nasq_token', 'logged-in')
  localStorage.setItem('nasq_user', email.value)
  router.push('/')
}
function register() {
  const users = JSON.parse(localStorage.getItem('nasq_users') || '[]')
  users.push({ email: email.value, password: password.value })
  localStorage.setItem('nasq_users', JSON.stringify(users))
  localStorage.setItem('nasq_token', 'logged-in')
  localStorage.setItem('nasq_user', email.value)
  router.push('/')
}

function handleSubmit(){
  const users = JSON.parse(localStorage.getItem('nasq_users') || '[]')
  const found = users.find((u:any)=>u.email===email.value)
  if(found){
    login()
  } else {
    users.push({ email: email.value, password: password.value })
    localStorage.setItem('nasq_users', JSON.stringify(users))
    localStorage.setItem('nasq_token', 'logged-in')
    localStorage.setItem('nasq_user', JSON.stringify({ email: email.value }))
    router.push('/')
  }
}

</script>
