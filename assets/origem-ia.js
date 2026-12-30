/* origem-ia.js - identifica visitas vindas de assistentes de IA */
(function(){try{
var M={'chatgpt.com':'ChatGPT','chat.openai.com':'ChatGPT','openai.com':'ChatGPT','perplexity.ai':'Perplexity','gemini.google.com':'Gemini','copilot.microsoft.com':'Copilot','claude.ai':'Claude','meta.ai':'Meta AI'};
var u='',r='',o='';
try{u=(new URLSearchParams(location.search).get('utm_source')||'').toLowerCase()}catch(e){}
try{r=new URL(document.referrer).hostname.toLowerCase()}catch(e){}
for(var k in M){var n=k.split('.')[0];if(u===k||u===n||u.indexOf(k)>-1||r===k||r.slice(-(k.length+1))==='.'+k){o=M[k];break}}
try{if(o)sessionStorage.setItem('rp_origem_ia',o);else o=sessionStorage.getItem('rp_origem_ia')||''}catch(e){}
if(!o)return;
var T=' Encontrei vocês pelo '+o+'.';
function fix(h){if(!h||h.indexOf('wa.me/')<0||h.indexOf(encodeURIComponent('Encontrei vocês pelo'))>-1)return h;
return h.indexOf('text=')>-1?h+encodeURIComponent(T):h+(h.indexOf('?')>-1?'&':'?')+'text='+encodeURIComponent(T.trim())}
function all(){var a=document.querySelectorAll('a[href*="wa.me/"]');for(var i=0;i<a.length;i++)a[i].href=fix(a[i].getAttribute('href'))}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',all);else all();
var w=window.open;window.open=function(h){if(typeof h==='string')arguments[0]=fix(h);return w.apply(window,arguments)};
window.dataLayer=window.dataLayer||[];
if(typeof window.gtag==='function')window.gtag('event','origem_ia',{ia:o});else window.dataLayer.push({event:'origem_ia',ia:o});
}catch(e){}})();
