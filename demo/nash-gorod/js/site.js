(()=>{
const $=i=>document.getElementById(i),D=$("data");if(!D)return;
const {P,IMG,G,cur:start}=JSON.parse(D.textContent);
const rub=n=>n.toLocaleString("ru-RU").replace(/\s/g,"\u00a0")+"\u00a0₽",by=Object.fromEntries(P.models.map(m=>[m.id,m])),minT=m=>Math.min(...Object.values(m.tiers));
const t=(id,v)=>{const e=$(id);if(e)e.textContent=v};
// погреб ставим уровнем земли на линию грунта
const im=$("s-img");let cur=start||"u10";
function place(){if(!im)return;const h=$("hero").getBoundingClientRect(),p=$("pit").getBoundingClientRect(),gy=$("sky").getBoundingClientRect().height,[g,ar]=G[cur]||[.25,1];
const mob=innerWidth<=900,W=p.width*(mob?.9:.96),B=mob&&!$("rail")?innerWidth*.62:p.height-(mob?6:0),A=mob?128:Math.min(gy*.5,236),H=Math.min(B/(1-g),A/g,W*ar),w=H/ar;
if(mob&&!$("rail"))$("pit").style.minHeight=Math.round((1-g)*H+14)+"px";im.style.height=H+"px";im.style.width=w+"px";im.style.left=(p.left-h.left+(p.width-w)/2)+"px";im.style.top=(gy-g*H)+"px";im.classList.add("on")}
if(im){new ResizeObserver(place).observe($("hero"));if(im.complete)place();else im.addEventListener("load",place)}
function show(id,sync){const m=by[id];cur=id;
t("s-name",m.name);t("s-dm",m.vol+" м³, "+m.dims+", масса "+m.mass+" т");t("s-min","от "+rub(minT(m)));t("s-key","от "+rub(minT(m)+m.mount));
t("s-keyl",m.big?"С монтажом, без техники":"Под ключ с монтажом");t("s-del",m.big?"технику и доставку с завода считает инженер":"плюс доставка: "+(m.fix?m.fix.toLocaleString("ru-RU")+" ₽ и ":"")+P.km+" ₽ за км");
const l=$("s-link");if(l)l.href=l.dataset.base+m.slug+(l.dataset.end||"");
for(const b of $("rail").children)b.setAttribute("aria-pressed",b.dataset.id===id);
im.classList.remove("on");const n=new Image;n.onload=n.onerror=()=>{im.srcset="";im.src=n.src;im.alt="Погреб "+m.name+" в разрезе";place()};n.src=IMG+id+(innerWidth*devicePixelRatio<620?"-s":"")+".webp";
if(sync!==false&&st.m!==id)pick(id)}
// калькулятор
const C=$("calc"),st={m:C&&C.dataset.model||"u10",t:"Базовый"};
const chips=(el,items,on)=>{el.innerHTML=items.map(([v,x])=>`<button type="button" data-v="${v}" aria-pressed="${v===on}">${x}</button>`).join("")};
function pick(id){if(!C)return;st.m=id;const m=by[id],ts=Object.keys(m.tiers);if(!ts.includes(st.t))st.t=ts[0];
chips($("c-model"),P.models.map(x=>[x.id,x.kind==="kesson"?"Кессон-погреб "+x.vol:x.name]),id);chips($("c-tier"),ts.map(x=>[x,x]),st.t);calc()}
function calc(){const m=by[st.m],km=+$("c-km").value,w=$("c-win").checked&&!m.big,warm=$("c-warm").checked&&m.warm;
const item=m.tiers[st.t],mount=m.mount+(w?P.winter:0)+(warm?m.warm:0),del=m.big?null:(m.fix||0)+km*P.km,total=item+mount+(del||0);
$("c-km").setAttribute("aria-valuetext",km+" км");t("c-kmo",km+" км");t("r-name",m.name+", "+st.t);t("r-item",rub(item));t("r-mount",rub(mount));
t("r-ml",m.big?"Монтаж без техники":"Монтаж с техникой");t("r-del",m.big?"считает инженер":rub(del));t("r-tl",m.big?"Итого без техники и доставки":"Итого под ключ");t("r-total",rub(total));
t("r-note",m.big?"Модель собирается из секций. Кран, перегруз и доставку с завода инженер считает под ваш участок":m.id==="u3"?"Экскаватор и работы по утеплению уже в цене монтажа":"Кран и экскаватор уже в цене монтажа");
$("c-kmw").hidden=$("c-winw").hidden=m.big;$("c-warm").closest("label").hidden=!m.warm;
$("f-calc").value=m.name+", "+st.t+(m.big?"":", "+km+" км"+(w?", зима":"")+(warm?", утепление":""))+": "+rub(total).replace(/\u00a0/g," ")}
if(C){$("c-model").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;pick(b.dataset.v);if($("rail")&&by[st.m].kind==="pogreb")show(st.m,false)});
$("c-tier").addEventListener("click",e=>{const b=e.target.closest("button");if(!b)return;st.t=b.dataset.v;pick(st.m)});
for(const i of["c-km","c-win","c-warm"])$(i).addEventListener("input",calc);
const q=new URLSearchParams(location.search).get("model");if(q&&by[q])st.m=q;pick(st.m)}
if($("rail"))$("rail").addEventListener("click",e=>{const b=e.target.closest("button");if(b)show(b.dataset.id)});
// панель внизу прячется, когда видна форма или калькулятор
const dk=document.querySelector(".dock");if(dk&&window.IntersectionObserver){const on=new Set,io=new IntersectionObserver(es=>{for(const e of es)e.isIntersecting?on.add(e.target):on.delete(e.target);dk.classList.toggle("off",on.size>0)});for(const e of[$("zayavka"),$("hero")||document.querySelector(".ph"),C])if(e)io.observe(e)}
// форма: до подключения Битрикс24 ничего не отправляет
const f=$("zayavka");if(f)f.addEventListener("submit",e=>{e.preventDefault();const bad=(f.tel.value.replace(/\D/g,"").length<10);$("f-bad").style.display=bad?"block":"none";$("f-ok").style.display=bad?"none":"block";if(bad)f.tel.focus()});
document.addEventListener("click",e=>{const b=document.querySelector(".burger[open]");if(b&&!b.contains(e.target))b.open=false});
})();
