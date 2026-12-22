(function(){
  // Mobile menu toggle
  var toggle=document.querySelector('.menu-toggle');
  var nav=document.getElementById('primary-nav');
  if(toggle&&nav){toggle.addEventListener('click',function(){var open=nav.classList.toggle('open');toggle.setAttribute('aria-expanded',open?'true':'false');});}
  document.addEventListener('click',function(e){if(nav&&toggle&&!nav.contains(e.target)&&e.target!==toggle&&nav.classList.contains('open')){nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');}});

  // RFQ form handling via Cloudflare Pages Function -> Brevo
  var forms=document.querySelectorAll('form[data-rfq-form]');
  forms.forEach(function(form){
    var status=form.querySelector('.form-status');
    function setStatus(msg,type){
      if(!status) return;
      status.textContent=msg;
      status.className='form-status visible '+type;
    }
    form.addEventListener('submit',async function(e){
      e.preventDefault();
      var required=form.querySelectorAll('[required]');var ok=true;
      required.forEach(function(f){if(!f.value){ok=false;f.setAttribute('aria-invalid','true');}else{f.removeAttribute('aria-invalid');}});
      if(!ok){setStatus('Please complete the required fields before sending.','error');return;}
      setStatus('Sending your inquiry…','success');

      // Push DataLayer / GA4 events
      window.dataLayer=window.dataLayer||[];
      var fileInput=form.querySelector('[name="file"]');
      window.dataLayer.push({event:'rfq_submit',form_id:form.id||'rfq-form',has_file:!!(fileInput&&fileInput.files.length)});
      if(typeof gtag==='function'){gtag('event','rfq_submit',{form_id:form.id||'rfq-form'});}

      try{
        var formData=new FormData(form);
        var res=await fetch('/api/quote',{method:'POST',body:formData});
        var data=await res.json();
        if(res.ok&&data.ok){
          setStatus(data.message||'Thank you. Your inquiry has been sent. We will reply within 1 business day.','success');
          form.classList.add('submitted');
        }else{
          setStatus((data.error||'Send failed')+'. Please email bpf2000@foxmail.com or use WhatsApp.','error');
        }
      }catch(err){
        setStatus('Network error. Please email bpf2000@foxmail.com directly or use WhatsApp.','error');
        console.error(err);
      }
    });
  });

  // CTA event tracking
  var eventLinks=document.querySelectorAll('[data-cta-event]');
  eventLinks.forEach(function(a){a.addEventListener('click',function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'cta_click',cta:a.getAttribute('data-cta-event')});if(typeof gtag==='function'){gtag('event','cta_click',{cta:a.getAttribute('data-cta-event')});}});});
})();
