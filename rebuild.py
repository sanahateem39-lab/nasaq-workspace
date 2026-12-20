t=open('src/App.vue').read()
start=t.find('async function sendAI(){')
end=t.find('</script>')
new='''async function sendAI(){
  const q=aiInput.value.trim(); if(!q) return;
  aiMsgs.value.push({from:'me',text:q}); aiInput.value='';
  let ans='';
  const low=q;
  if(low.includes('كيكة')||low.includes('كيك')) ans='طريقة الكيكة:\\nالمكونات: 2 كوب طحين، 1 كوب سكر، 3 بيض، نص كوب زيت، 1 كوب حليب، بيكنج باودر، فانيلا\\nالطريقة: اخلطي البيض والسكر، ضيفي الزيت والحليب، ضيفي الطحين، حطيها بالفرن 180 درجة 35 دقيقة - وصحتين!';
  else if(low.includes('قصة')) ans='كان يا ما كان، في بنت اسمها أمل، كانت تحلم تصير مصممة مشهورة، وكانت كل يوم تتعلم شي جديد، لحد ما صارت أحلى مصممة ببلدها!';
  else if(low.includes('مشروع')||low.includes('افكار')) ans='أحلى أفكار مشاريع:\\n1. أكل بيتي 2. اكسسوارات هاند ميد 3. تصميم سوشيال ميديا 4. تدريس اونلاين 5. متجر الكتروني - أي واحد عجبك؟';
  else if(low.includes('مرحبا')||low.includes('هاي')||low.includes('سلام')) ans='أهلين! كيفك؟ أنا مبسوطة انك هون! اسأليني أي شي بدك ياه!';
  else if(low.includes('عاصمة')) ans='عواصم: فرنسا باريس، اليابان طوكيو، فلسطين القدس، مصر القاهرة، السعودية الرياض - اسأليني عن أي دولة!';
  else if(low.includes('نكتة')||low.includes('ضحك')) ans='واحد راح للدكتور قله دكتور كل ما اشرب قهوة بتوجعني عيني، قله الدكتور شيل الملعقة من الكاسة! 😂';
  else ans='سؤال حلو عن: '+q+'\\n\\nخليني اشرحلك: هاد الموضوع مهم ولازم نفهمه منيح، أول شي نتعلم عنه، تاني شي نجربه بحياتنا، تالت شي ما نستسلم!\\n\\nاحكيلي تفاصيل اكتر وانا بشرحلك اكتر!';
  aiMsgs.value.push({from:'ai',text:ans});
}
'''
t=t[:start]+new+t[end:]
open('src/App.vue','w').write(t)
print('rebuilt!')
