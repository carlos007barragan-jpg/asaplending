/* ASAP Lending — site behavior: nav, lead forms, calculators, application wizard */
(function(){
  var ES = document.documentElement.lang === 'es';
  var API = 'https://zfflgvjnkcjnbwydurlp.supabase.co/functions/v1/public';
  var PHONE = '(844) 753-2727';
  var T = ES ? {
    sending:'Enviando…', ok:'Recibido. Una persona de nuestro equipo le llamará pronto.',
    err:'No se pudo enviar desde aquí. Llame al '+PHONE+'.',
    strong:'sólido', works:'funciona', thin:'ajustado', next:'Continuar', req:'Complete los campos marcados antes de continuar.'
  } : {
    sending:'Sending…', ok:'Received. A decision-maker on our team will call you shortly.',
    err:'That did not send from here. Call '+PHONE+'.',
    strong:'strong', works:'works', thin:'thin', next:'Continue', req:'Fill in the marked fields before you continue.'
  };
  function $(id){return document.getElementById(id)}
  function money(n){n=Math.round(n||0);return (n<0?'-$':'$')+Math.abs(n).toLocaleString('en-US')}
  function val(id){var e=$(id);return e?(parseFloat(String(e.value).replace(/[^0-9.\-]/g,''))||0):0}

  var y=$('yr'); if(y) y.textContent=new Date().getFullYear();

  /* nav */
  var b=document.querySelector('.burger');
  if(b) b.addEventListener('click',function(){var o=document.body.classList.toggle('navopen');b.setAttribute('aria-expanded',o?'true':'false')});

  /* lead forms */
  function post(form,data,msgEl,btn){
    var label=btn.textContent; btn.disabled=true; btn.textContent=T.sending;
    msgEl.className='fmsg';
    fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)})
      .then(function(r){if(!r.ok) throw new Error(r.status);return r.json()})
      .then(function(){msgEl.textContent=T.ok;msgEl.className='fmsg ok';form.reset();btn.style.display='none';try{sessionStorage.setItem('asap_lead',form.getAttribute('data-lead')||form.id||'lead')}catch(e){};setTimeout(function(){location.href='thank-you.html'},600)})
      .catch(function(){msgEl.textContent=T.err;msgEl.className='fmsg err';btn.disabled=false;btn.textContent=label});
  }
  document.querySelectorAll('form[data-lead]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var d={}; new FormData(f).forEach(function(v,k){d[k]=v});
      var extra=[]; ['state','address'].forEach(function(k){if(d[k]){extra.push(k+': '+d[k]);delete d[k]}});
      if(extra.length) d.msg=(extra.join(' · ')+(d.msg?'\n'+d.msg:''));
      var sms=f.querySelector('[name=sms_consent]');
      if(sms){d.sms_consent=sms.checked?'yes':'no';d.msg=(d.msg?d.msg+'\n':'')+'Text consent: '+(sms.checked?'YES, box checked '+new Date().toISOString():'no, do not text');}
      d.source='ASAP Lending — '+f.getAttribute('data-lead')+(ES?' (ES)':'');
      d.page=location.pathname;
      post(f,d,f.querySelector('.fmsg'),f.querySelector('button[type=submit]'));
    });
  });

  /* flip deal calculator */
  if($('fc-buy')){
    var fc=function(){
      var buy=val('fc-buy'),rehab=val('fc-rehab'),arv=val('fc-arv'),mo=val('fc-mo'),rate=val('fc-rate')/100,pts=val('fc-pts')/100,down=val('fc-down')/100,sell=val('fc-sell')/100;
      var cost=buy+rehab, loan=cost*(1-down), cash=cost-loan, fee=loan*pts, carry=loan*rate/12*mo, sc=arv*sell;
      var net=arv-cost-fee-carry-sc, roi=cash+fee+carry>0?net/(cash+fee+carry)*100:0;
      $('fc-loan').textContent=money(loan); $('fc-cash').textContent=money(cash);
      $('fc-fee').textContent=money(fee); $('fc-carry').textContent=money(carry);
      $('fc-sc').textContent=money(sc); $('fc-roi').textContent=roi.toFixed(0)+'%';
      $('fc-net').textContent=money(net);
      $('fc-netbox').className='o big '+(net>=0?'pos':'neg');
    };
    document.querySelectorAll('[id^="fc-"]').forEach(function(e){if(e.tagName==='INPUT')e.addEventListener('input',fc)}); fc();
  }

  /* max offer (rule-of-thumb) */
  if($('mo-arv')){
    var mo=function(){
      var arv=val('mo-arv'),rep=val('mo-rep'),pct=val('mo-pct')/100,fee=val('mo-fee');
      $('mo-out').textContent=money(arv*pct-rep-fee);
      $('mo-line').textContent=money(arv)+' × '+(pct*100).toFixed(0)+'% − '+money(rep)+(fee?' − '+money(fee):'');
    };
    ['mo-arv','mo-rep','mo-pct','mo-fee'].forEach(function(i){$(i).addEventListener('input',mo)}); mo();
  }

  /* DSCR */
  if($('dr-loan')){
    var dr=function(){
      var L=val('dr-loan'),R=val('dr-rent'),TI=val('dr-ti'),h='';
      [5.5,6,6.5,7,7.5,8,8.5].forEach(function(rt){
        var r=rt/100/12,n=360,pi=L*r/(1-Math.pow(1+r,-n)),piti=pi+TI,d=piti>0?R/piti:0;
        var c=d>=1.2?'s':d>=1?'w':'t', w=d>=1.2?T.strong:d>=1?T.works:T.thin;
        h+='<tr><td class="num-c">'+rt.toFixed(1)+'%</td><td class="num-c">'+money(pi)+'</td><td class="num-c">'+money(piti)+'</td><td class="num-c"><b>'+d.toFixed(2)+'</b></td><td><span class="verdict '+c+'">'+w+'</span></td></tr>';
      });
      $('dr-body').innerHTML=h;
    };
    ['dr-loan','dr-rent','dr-ti'].forEach(function(i){$(i).addEventListener('input',dr)}); dr();
  }

  /* application wizard */
  var wf=$('apply-form');
  if(wf){
    wf.classList.add('js-wiz');
    var sets=[].slice.call(wf.querySelectorAll('fieldset')), dots=[].slice.call(document.querySelectorAll('.wiz-prog div')), cur=0, wmsg=wf.querySelector('.fmsg');
    var summary=function(){
      var d={}; new FormData(wf).forEach(function(v,k){if(v&&k!=='company'&&k!=='agree')d[k]=v});
      var lines=[]; wf.querySelectorAll('[data-label]').forEach(function(el){
        var k=el.name; if(el.type==='radio'&&!el.checked) return;
        if(d[k]) lines.push(el.getAttribute('data-label')+': '+d[k]);
      });
      return lines.join('\n');
    };
    var show=function(i){
      cur=i; sets.forEach(function(s,k){s.classList.toggle('on',k===i)});
      dots.forEach(function(s,k){s.className=k===i?'on':(k<i?'done':'')});
      if(i===sets.length-1) $('apply-review').textContent=summary();
      wmsg.className='fmsg';
      var top=wf.getBoundingClientRect().top+window.scrollY-110; if(window.scrollY>top) window.scrollTo(0,top);
    };
    var valid=function(i){
      var ok=true; sets[i].querySelectorAll('input,select,textarea').forEach(function(el){if(!el.checkValidity()){ok=false}});
      if(!ok){var bad=sets[i].querySelector(':invalid'); if(bad&&bad.reportValidity) bad.reportValidity(); wmsg.textContent=T.req; wmsg.className='fmsg err'}
      return ok;
    };
    wf.querySelectorAll('[data-next]').forEach(function(x){x.addEventListener('click',function(){if(valid(cur)) show(cur+1)})});
    wf.querySelectorAll('[data-back]').forEach(function(x){x.addEventListener('click',function(){show(cur-1)})});
    wf.addEventListener('submit',function(e){
      e.preventDefault(); if(!valid(cur)) return;
      var fd=new FormData(wf);
      var d={name:fd.get('name'),phone:fd.get('phone'),email:fd.get('email'),company:fd.get('company')||'',
        interest:'Investor lending — '+(fd.get('loan_type')||'Application'),
        msg:'ONLINE APPLICATION\n'+summary(),
        source:'ASAP Lending — Online application'+(ES?' (ES)':''),page:location.pathname};
      post(wf,d,wmsg,wf.querySelector('button[type=submit]'));
    });
    show(0);
  }

  /* photo gallery appears only when the photo files exist */
  var g=document.querySelector('[data-gallery]');
  if(g){
    g.querySelectorAll('img').forEach(function(im){
      var ok=function(){g.hidden=false}, bad=function(){var f=im.closest('figure'); if(f) f.remove()};
      if(im.complete){im.naturalWidth?ok():bad()} else {im.addEventListener('load',ok); im.addEventListener('error',bad)}
    });
  }
})();

/* fix-and-flip program calculator */
(function(){
  var g=function(i){return document.getElementById(i)};
  if(!g('pc-price'))return;
  var num=function(i){return parseFloat(String(g(i).value).replace(/[^0-9.]/g,''))||0};
  var $$=function(n){n=Math.round(n||0);return (n<0?'-$':'$')+Math.abs(n).toLocaleString('en-US')};
  var es=(document.documentElement.lang||'').indexOf('es')===0;
  var OPT=[{n:1,rate:18,pts:0},{n:2,rate:11,pts:4}];
  function run(){
    var price=num('pc-price'),rehab=num('pc-rehab'),arv=num('pc-arv'),asis=num('pc-asis'),tier=parseFloat(g('pc-tier').value)||0;
    var ratio=arv?((price+rehab)/arv*100):0;
    g('pc-ltarv').textContent=ratio.toFixed(1)+'%';
    g('pc-ltarv').className=ratio>65?'over':'';
    var adv=Math.min(price,asis?asis*0.9:price)+rehab;
    var loan=Math.max(0,Math.min(adv,arv*0.65));
    var gap=Math.max(0,price+rehab-loan);
    var brk=price*tier/100, res=[];
    OPT.forEach(function(o){
      var mo=loan*o.rate/100/12, orig=loan*o.pts/100, cash=gap+orig+750+brk;
      var p='pc-'+o.n+'-';
      g(p+'loan').textContent=$$(loan);
      g(p+'rate').textContent=o.rate+'% '+(es?'solo intereses':'interest only');
      g(p+'mo').textContent=$$(mo);
      g(p+'orig').textContent=$$(orig)+' ('+o.pts+' '+(es?'puntos':'points')+')';
      g(p+'adm').textContent=$$(750);
      g(p+'brk').textContent=$$(brk)+' ('+tier+' '+(es?(tier===1?'punto':'puntos'):(tier===1?'point':'points'))+')';
      g(p+'gap').textContent=$$(gap);
      g(p+'cash').textContent=$$(cash);
      g(p+'int').textContent=$$(mo*6);
      res.push({mo:mo,cash:cash});
    });
    g('pc-d-mo').textContent=$$(res[0].mo-res[1].mo);
    g('pc-d-up').textContent=$$(res[1].cash-res[0].cash);
    g('pc-d-int').textContent=$$((res[0].mo-res[1].mo)*6);
    if(g('pc-msg')) g('pc-msg').value='CALCULATOR DEAL\nPurchase price: '+$$(price)+'\nRehab budget: '+$$(rehab)+'\nARV: '+$$(arv)+'\nAs-is value: '+$$(asis)+'\nASAP fee tier: '+tier+' pts\nLoan to ARV: '+ratio.toFixed(1)+'%\nEst. max loan: '+$$(loan)+'\nOption 1 (18%, 0 pts): '+$$(res[0].mo)+'/mo, cash at closing '+$$(res[0].cash)+'\nOption 2 (11%, 4 pts): '+$$(res[1].mo)+'/mo, cash at closing '+$$(res[1].cash);
  }
  ['pc-price','pc-rehab','pc-arv','pc-asis'].forEach(function(i){g(i).addEventListener('input',run)});
  g('pc-tier').addEventListener('change',run); run();
})();

/* fix-and-flip: scroll reveal and stat count-up */
(function(){
  if(!document.querySelector('.statsec'))return;
  var calm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els=document.querySelectorAll('.prog,.proj,.tiers,.pc-in,.pc-cmp,.pc-cta,#terms .check,.tablewrap');
  if(calm||!('IntersectionObserver' in window))return;
  els.forEach(function(e){e.classList.add('rv')});
  var io=new IntersectionObserver(function(en){en.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.12});
  els.forEach(function(e){io.observe(e)});
  document.querySelectorAll('.statbar b').forEach(function(b){
    var m=/^(\d+)%$/.exec(b.textContent.trim()); if(!m)return;
    var end=+m[1],t0=null;
    function step(t){if(!t0)t0=t;var k=Math.min(1,(t-t0)/900);b.textContent=Math.round(end*(1-Math.pow(1-k,3)))+'%';if(k<1)requestAnimationFrame(step)}
    b.textContent='0%';requestAnimationFrame(step);
  });
})();


/* thank-you page: report the lead once to Google, if a Google tag is installed */
(function(){
  if(!/thank-you\.html/.test(location.pathname))return;
  var src=null; try{src=sessionStorage.getItem('asap_lead');sessionStorage.removeItem('asap_lead')}catch(e){}
  if(src&&typeof window.gtag==='function'){window.gtag('event','generate_lead',{lead_source:src})}
})();

/* construction time-lapse: pause button and stage tracker */
(function(){
  var v=document.querySelector('.tl-vid'); if(!v)return;
  var btn=document.querySelector('.tl-btn'), steps=[].slice.call(document.querySelectorAll('.tl-steps li'));
  var es=(document.documentElement.lang||'').indexOf('es')===0;
  var calm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function label(){btn.textContent=v.paused?(es?'Reproducir':'Play'):(es?'Pausar':'Pause');btn.setAttribute('aria-pressed',v.paused?'true':'false')}
  if(calm){v.removeAttribute('autoplay');v.pause()}
  btn.addEventListener('click',function(){if(v.paused){v.play()}else{v.pause()}});
  v.addEventListener('play',label); v.addEventListener('pause',label); label();
  v.addEventListener('timeupdate',function(){
    if(!v.duration)return; var i=Math.min(steps.length-1,Math.floor(v.currentTime/v.duration*steps.length));
    steps.forEach(function(li,n){li.classList.toggle('on',n===i)});
  });
})();
