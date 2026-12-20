<template>
<div class="admin">
<h2>تحكم بالمستخدمين</h2>
<div>الكل: {{ users.length }} | ادمن: {{ admins }} | محظور: {{ blockedCount }}</div>
<input v-model="search" placeholder="بحث..." />
<div class="add">
<input v-model="name" placeholder="اسم جديد" />
<select v-model="role"><option>user</option><option>admin</option></select>
<button @click="addUser">اضافة</button>
</div>
<div v-for="(u,i) in filtered" class="row">
<span>{{ u.name }} - {{ u.role }} <b v-if="u.blocked">محظور</b></span>
<button @click="toggleRole(u)">تبديل دور</button>
<button @click="toggleBlock(u)">حظر</button>
<button @click="delUser(u)">حذف</button>
</div></div></template>
<script setup>
import {ref,computed} from 'vue'
defineProps(['tasks','projects','notes'])
const name=ref('')
const search=ref('')
const role=ref('user')
const users=ref([{name:'سنا',role:'admin',blocked:false},{name:'احمد',role:'user',blocked:false}])
const filtered=computed(()=>users.value.filter(u=>u.name.includes(search.value)))
const admins=computed(()=>users.value.filter(u=>u.role=='admin').length)
const blockedCount=computed(()=>users.value.filter(u=>u.blocked).length)
function delUser(u){users.value=users.value.filter(x=>x!==u)}
function toggleRole(u){u.role=u.role=='admin'?'user':'admin'}
</script>
<style>.admin{padding:20px}.row{background:#fff;padding:10px;margin:6px 0;border-radius:10px}</style>
