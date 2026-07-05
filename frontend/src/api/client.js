const BASE_URL="http://127.0.0.1:8000";
const headers={"Content-Type":"application/json","X-Demo-Role":"Developer"};
async function req(path,opt={}){const r=await fetch(BASE_URL+path,{...opt,headers:{...headers,...(opt.headers||{})}});let d=null;try{d=await r.json()}catch{}if(!r.ok){const m=d?.message||d?.detail?.message||d?.detail||`Request failed ${r.status}`;const e=new Error(typeof m==="string"?m:JSON.stringify(m));e.data=d;throw e}return d}
export const api={
 health:()=>req('/api/v1/health'), stats:()=>req('/api/v1/dashboard/stats'),
 docs:()=>req('/api/v1/documents'), ingest:(b)=>req('/api/v1/documents/ingest',{method:'POST',body:JSON.stringify(b)}), doc:(id)=>req(`/api/v1/documents/${encodeURIComponent(id)}`), docStatus:(id)=>req(`/api/v1/documents/${encodeURIComponent(id)}/ingestion-status`),
 errorCode:(c)=>req(`/api/v1/error-codes/${encodeURIComponent(c)}`), ask:(b)=>req('/api/v1/chat/ask',{method:'POST',body:JSON.stringify(b)}),
 analyze:(b)=>req('/api/v1/incidents/analyze',{method:'POST',body:JSON.stringify(b)}), analysis:(id)=>req(`/api/v1/incidents/${encodeURIComponent(id)}`), ticket:(b)=>req('/api/v1/tickets/draft',{method:'POST',body:JSON.stringify(b)}), feedback:(b)=>req('/api/v1/feedback',{method:'POST',body:JSON.stringify(b)})
};