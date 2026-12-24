const express = require('express')
const cors = require('cors')
const fs = require('fs')
const path = require('path')
const app = express()
app.use(cors())
app.use(express.json())
const FILE = path.join(__dirname, 'users.json')
if(!fs.existsSync(FILE)) fs.writeFileSync(FILE, '[]')
function read(){ return JSON.parse(fs.readFileSync(FILE)) }
function save(u){ fs.writeFileSync(FILE, JSON.stringify(u)) }
app.post('/api/signup', (req,res)=>{
const {name,email,password} = req.body
if(!name||!email||!password) return res.status(400).json({error:'عبي كل الخانات'})
const users = read()
if(users.find(u=>u.email===email)) return res.status(400).json({error:'الحساب موجود'})
users.push({name,email,password})
save(users)
res.json({message:'تم', user:{name,email}})
})
app.post('/api/login', (req,res)=>{
const {email,password} = req.body
const u = read().find(x=>x.email===email && x.password===password)
if(!u) return res.status(400).json({error:'غلط'})
res.json({message:'تم', user:{name:u.name,email:u.email}})
})
app.use(express.static('dist')); app.use( (req,res)=>{ if(req.path.startsWith('/api')) return res.status(404).json({error:'not found'}); res.sendFile(require('path').join(__dirname,'../dist/index.html')) })
app.listen(process.env.PORT || 3000, ()=>console.log('Backend on 3000'))
