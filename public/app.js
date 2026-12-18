(function(){
var h=document.querySelector('header'),b=document.getElementById('mb');
b.addEventListener('click',function(){var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){h.classList.remove('open');b.setAttribute('aria-expanded',false)}});
document.querySelectorAll('.yr').forEach(function(e){e.textContent=new Date().getFullYear()});
document.querySelectorAll('form[data-netlify],form[data-ajax]').forEach(function(f){f.addEventListener('submit',function(e){
 e.preventDefault();if(!f.checkValidity()){f.reportValidity();return}
 var m=f.querySelector('.msg'),s=f.querySelector('button');s.disabled=true;m.className='msg';m.textContent='Sending…';
 var aj=f.hasAttribute('data-ajax'),req=aj?fetch(f.action.replace('formsubmit.co/','formsubmit.co/ajax/'),{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){if(d.success==='false'||d.success===false)throw 0}):fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},body:new URLSearchParams(new FormData(f)).toString()}).then(function(r){if(!r.ok)throw 0});
 req
 .then(function(){f.reset();m.className='msg ok';m.textContent='Thank you. Your inquiry has been sent and we will reply by email as soon as we can.'})
 .catch(function(){m.className='msg err';m.textContent='Sorry, something went wrong. Please email majoetechwave@gmail.com or message us on WhatsApp.'})
 .then(function(){s.disabled=false})})});

function openD(d){if(!d||d.open)return;if(d.showModal)d.showModal();else d.setAttribute('open','')}
document.addEventListener('click',function(e){
 var x=e.target.closest('[data-close]');if(x){var dd=x.closest('dialog');if(dd)dd.close();return}
 var c=e.target.closest('a.ind-card');if(c){var d=document.getElementById('d-'+c.dataset.ind);if(d&&d.showModal){e.preventDefault();openD(d)}return}
 var v=e.target.closest('a.view');if(v){var w=document.getElementById('viewer');if(w&&w.showModal){e.preventDefault();w.querySelector('img').src=v.dataset.full;w.querySelector('.vw-t').textContent=v.dataset.title||'Design preview';w.querySelector('.vw-body').scrollTop=0;openD(w)}return}
 if(e.target.tagName==='DIALOG'){var r=e.target.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.target.close()}
});
var fbs=document.querySelectorAll('.fb');
function filt(k){fbs.forEach(function(b){var on=b.dataset.f===k;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
 document.querySelectorAll('.gw .wk').forEach(function(w){w.hidden=!(k==='all'||w.dataset.ind===k)})}
fbs.forEach(function(b){b.addEventListener('click',function(){filt(b.dataset.f);history.replaceState(null,'',b.dataset.f==='all'?location.pathname:'#'+b.dataset.f)})});
if(fbs.length){var hh=location.hash.slice(1);filt(hh&&document.querySelector('.fb[data-f="'+hh+'"]')?hh:'all')}
})();
