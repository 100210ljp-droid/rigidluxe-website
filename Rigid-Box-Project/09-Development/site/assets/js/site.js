(function(){
  // Mobile menu toggle
  var toggle=document.querySelector('.menu-toggle');
  var nav=document.getElementById('primary-nav');
  if(toggle&&nav){
    toggle.addEventListener('click',function(){
      var open=nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded',open?'true':'false');
      toggle.textContent=open?'Close':'Menu';
      document.body.classList.toggle('nav-open',open);
    });
  }
  // Mobile accordion for mega menu groups
  document.querySelectorAll('.nav-item.has-mega > .nav-link').forEach(function(link){
    link.addEventListener('click',function(e){
      var isMobile=window.matchMedia('(max-width:900px)').matches;
      if(!isMobile) return;
      var item=link.parentElement;
      // On mobile the group heading toggles the mega panel; the "View all" link inside still navigates.
      e.preventDefault();
      var isOpen=item.classList.toggle('open');
      link.setAttribute('aria-expanded',isOpen?'true':'false');
    });
  });

  // Search panel toggle
  var sToggle=document.querySelector('.search-toggle');
  var sPanel=document.getElementById('site-search');
  if(sToggle&&sPanel){
    sToggle.addEventListener('click',function(){
      var open=sPanel.hidden;
      sPanel.hidden=!open;
      sToggle.setAttribute('aria-expanded',open?'true':'false');
      if(open){var q=document.getElementById('q');if(q) q.focus();}
    });
    document.addEventListener('keydown',function(e){
      if(e.key==='Escape'&&!sPanel.hidden){sPanel.hidden=true;sToggle.setAttribute('aria-expanded','false');}
    });
  }

  // Close mobile nav when a normal link inside it is clicked
  if(nav&&toggle){
    nav.addEventListener('click',function(e){
      var isMobile=window.matchMedia('(max-width:900px)').matches;
      if(!isMobile) return;
      var a=e.target.closest('a');
      // 手风琴标题（href="#"）只负责展开分组，不关闭主菜单
      if(!a||a.classList.contains('nav-link')) return;
      nav.classList.remove('open');toggle.setAttribute('aria-expanded','false');toggle.textContent='Menu';document.body.classList.remove('nav-open');
    });
  }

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
      // Anti-spam honeypot: hidden field filled means bot
      var hp=form.querySelector('[name="website"]');
      if(hp&&hp.value){setStatus('Your inquiry could not be sent. Please email us directly.','error');return;}
      // File size guard (15 MB)
      var fi=form.querySelector('input[type="file"]');
      if(fi&&fi.files&&fi.files.length&&fi.files[0].size>15*1024*1024){setStatus('The file is larger than 15 MB. Please send it by email or share a link.','error');return;}
      setStatus('Sending your inquiry…','success');

      // Push DataLayer / GA4 events
      window.dataLayer=window.dataLayer||[];
      var fileInput=form.querySelector('[name="file"]');
      window.dataLayer.push({event:'rfq_submit',form_id:form.id||'rfq-form',has_file:!!(fileInput&&fileInput.files.length)});
      if(typeof gtag==='function'){gtag('event','rfq_submit',{form_id:form.id||'rfq-form'});}

      try{
        var formData=new FormData(form);
        // Attribution: UTM / referrer / AI source, persisted with the inquiry
        try{
          var a=JSON.parse(sessionStorage.getItem('rl_attr')||'{}');
          Object.keys(a).forEach(function(k){ if(a[k]) formData.append('attr_'+k, a[k]); });
          formData.append('landing_page', (a.landing||location.pathname+location.search));
          formData.append('page_url', location.href);
        }catch(e2){}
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

  // Attribution capture (first touch in session): utm_*, gclid, msclkid, AI referrers, referrer domain
  (function(){
    try{
      var qp=new URLSearchParams(location.search);
      var keys=['utm_source','utm_medium','utm_campaign','utm_term','utm_content','gclid','msclkid'];
      var attr={};
      keys.forEach(function(k){ if(qp.get(k)) attr[k]=qp.get(k); });
      var ref=document.referrer||'';
      if(ref){
        attr.referrer=ref;
        var h=ref.replace(/^https?:\/\//,'').split('/')[0].toLowerCase();
        var ai=['chatgpt.com','chat.openai.com','perplexity.ai','gemini.google.com','copilot.microsoft.com','claude.ai','you.com','poe.com','kimi.moonshot.cn','doubao.com','meta.ai','grok.com'];
        attr.referrer_domain=h;
        attr.ai_source=ai.some(function(d){return h===d||h.indexOf(d)>=0;})?'1':'0';
      }
      if(!attr.utm_source&&!attr.referrer) attr.direct='1';
      attr.landing=location.pathname+location.search;
      var prev=null;
      try{ prev=JSON.parse(sessionStorage.getItem('rl_attr')||'null'); }catch(e){}
      if(!prev){ sessionStorage.setItem('rl_attr', JSON.stringify(attr)); }
    }catch(e){}
  })();

  // CTA event tracking
  var eventLinks=document.querySelectorAll('[data-cta-event]');
  eventLinks.forEach(function(a){a.addEventListener('click',function(){window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:'cta_click',cta:a.getAttribute('data-cta-event')});if(typeof gtag==='function'){gtag('event','cta_click',{cta:a.getAttribute('data-cta-event')});}});});
})();
