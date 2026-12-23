async function calculateIncome(){
  const salary=parseFloat(document.getElementById('salary').value)||0;
  const otherIncome=parseFloat(document.getElementById('otherIncome').value)||0;
  const deductions=parseFloat(document.getElementById('deductions').value)||0;
  const res=await fetch('/calculate-income',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({salary,otherIncome,deductions})});
  const data=await res.json();
  document.getElementById('result').innerHTML=
    'Total Income: Rs.'+data.total_income.toLocaleString('en-IN')+'<br>'+
    'Taxable Income: Rs.'+data.taxable_income.toLocaleString('en-IN')+'<br>'+
    'Income Tax: Rs.'+data.income_tax.toLocaleString('en-IN')+'<br>'+
    'Cess (4%): Rs.'+data.cess.toLocaleString('en-IN')+'<br>'+
    '<b>Total Tax Payable: Rs.'+data.total_tax.toLocaleString('en-IN')+'</b>';
}
async function askAssistant(){
  const input=document.getElementById('chatInput');
  const box=document.getElementById('chatBox');
  const message=input.value.trim();
  if(!message) return;
  box.textContent+='You: '+message+'\n';
  const res=await fetch('/assistant',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({message})});
  const data=await res.json();
  box.textContent+='Assistant: '+data.reply+'\n\n';
  input.value='';
}
