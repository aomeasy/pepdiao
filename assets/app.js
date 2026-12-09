(function(){
var d=document,$=function(s){return d.querySelector(s)};
var theme=d.documentElement.getAttribute("data-theme")||"light",lang="th";
try{lang=localStorage.getItem("lang")||"th"}catch(e){}
var SUN='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
var MOON='<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/></svg>';
function paintTheme(){d.documentElement.setAttribute("data-theme",theme);$("#theme").innerHTML=theme==="dark"?SUN:MOON}
function paintLang(){
 d.documentElement.lang=lang;
 [].forEach.call(d.querySelectorAll("[data-en]"),function(el){if(el.getAttribute("data-th")===null)el.setAttribute("data-th",el.innerHTML);el.innerHTML=lang==="en"?el.getAttribute("data-en"):el.getAttribute("data-th")});
 $("#langName").textContent=lang==="en"?"English":"ไทย";var f=$("#flag");f.className="flag"+(lang==="en"?" en":"");f.textContent=lang==="en"?"EN":"";
}
$("#theme").onclick=function(){theme=theme==="dark"?"light":"dark";try{localStorage.setItem("theme",theme)}catch(e){}paintTheme()};
var lb=$("#langBtn"),lm=$("#langMenu");
lb.onclick=function(e){e.stopPropagation();var o=lm.classList.toggle("open");lb.setAttribute("aria-expanded",o)};
d.addEventListener("click",function(){lm.classList.remove("open");lb.setAttribute("aria-expanded","false")});
[].forEach.call(lm.querySelectorAll("button"),function(b){b.onclick=function(){lang=b.getAttribute("data-l");try{localStorage.setItem("lang",lang)}catch(e){}paintLang()}});
$("#burger").onclick=function(){var o=$("#links").classList.toggle("open");this.setAttribute("aria-expanded",o)};
var cf=$("#cf");if(cf)cf.onsubmit=function(ev){ev.preventDefault();var f=cf.elements;
 location.href="mailto:"+cf.getAttribute("data-mail")+"?subject="+encodeURIComponent("สอบถามจากเว็บ: "+f.n.value)+"&body="+encodeURIComponent(f.m.value+"\n\nติดต่อกลับ: "+f.c.value)};
paintTheme();paintLang();
})();
