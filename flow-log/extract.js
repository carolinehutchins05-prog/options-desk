// Paste into javascript_tool on a loaded Barchart options table page. Returns CSV text (top 20 rows, free tier).
(function(){
function deep(n){let t='';for(const c of n.childNodes){if(c.nodeType===3)t+=c.textContent;else if(c.nodeType===1&&c.tagName!=='STYLE'){t+=deep(c);if(c.shadowRoot)t+=deep(c.shadowRoot);t+='\t'}}return t}
const r=document.querySelector('bc-data-grid').shadowRoot;
const rows=[...r.querySelectorAll('set-class.row')];
const clean=s=>s.split('\t').map(x=>x.replace(/\s+/g,' ').trim()).filter(x=>x&&x!=='Details'&&!x.startsWith(':host'));
const out=rows.map(x=>{const a=clean(deep(x));if(a[1]===a[0])a.splice(1,1);const o=a;return o.map(v=>'"'+v.replace(/"/g,'""')+'"').join(',')});
return out.join('\n');
})()
