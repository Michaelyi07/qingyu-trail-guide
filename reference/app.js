const survey={
  "points": [
    [
      "A",
      "松门入口",
      111,
      421,
      240
    ],
    [
      "B",
      "杉林岔口",
      305,
      270,
      254
    ],
    [
      "C",
      "望湖台",
      643,
      119,
      278
    ],
    [
      "D",
      "栖鸟亭",
      587,
      438,
      248
    ]
  ],
  "segments": [
    [
      "pine",
      "A",
      "B",
      350,
      true,
      "松针径",
      "M111 421 C180 411 139 334 211 351 S239 274 305 270"
    ],
    [
      "ridge",
      "B",
      "C",
      480,
      false,
      "石阶岭",
      "M305 270 C351 251 324 171 403 197 S476 115 535 144 Q591 168 643 119"
    ],
    [
      "bend",
      "B",
      "C",
      600,
      true,
      "缓坡支线",
      "M305 270 C343 325 391 249 445 297 S577 307 551 256 S673 233 643 119"
    ],
    [
      "bird",
      "B",
      "D",
      410,
      true,
      "林下径",
      "M305 270 Q321 381 404 372 T509 419 Q543 452 587 438"
    ]
  ]
}
const $=id=>document.getElementById(id)
const sites=new Map(survey.points.map(([id,name,x,y,z])=>[id,{name,x,y,z}]))
const paths=survey.segments.map(([id,start,end,length,accessible,name])=>({id,start,end,length,accessible,name}))
let closed=false,access=false,here='C',scale=1,frame
const media=matchMedia('(prefers-reduced-motion: reduce)')
function barred(e){return (closed&&e.id==='ridge')||(access&&!e.accessible)}
function findRoute(to){
 const queue=[{site:'A',meters:0,edges:[]}],seen=new Set()
 while(queue.length){
   queue.sort((a,b)=>a.meters-b.meters)
   const u=queue.shift()
   if(seen.has(u.site))continue
   if(u.site===to)return u
   seen.add(u.site)
   for(const e of paths)if(e.start===u.site&&!barred(e)){
     queue.push({site:e.end,meters:u.meters+e.length,edges:[...u.edges,e]})
   }
 }
}
function drawRoute(edges){
 cancelAnimationFrame(frame)
 for(const e of paths){
   const path=$(e.id)
   path.classList.toggle('barred',barred(e))
   path.classList.toggle('lit',edges.includes(e))
   path.style.strokeDashoffset=''
 }
 const total=edges.reduce((s,e)=>s+e.length,0)
 function reveal(t){
   let cursor=total*(1-(1-t)**3)
   for(const e of edges){
     $(e.id).style.strokeDashoffset=1-Math.max(0,Math.min(1,cursor/e.length))
     cursor-=e.length
   }
 }
 if(media.matches||!edges.length){reveal(1);return}
 let start
 function tick(t){
   start??=t
   const p=Math.min(1,(t-start)/560)
   reveal(p)
   if(p<1)frame=requestAnimationFrame(tick)
 }
 reveal(0);frame=requestAnimationFrame(tick)
}
function refresh(){
 const place=sites.get(here),route=findRoute(here),last=route?.edges.at(-1)
 const slope=last?(place.z-sites.get(last.start).z)*100/last.length:null
 for(const [id] of sites)$('node'+id).setAttribute('aria-pressed',id===here)
 $('which').textContent=here+'　'+place.name
 $('height').textContent=place.z+' m'
 $('distance').textContent=route?route.meters+' m':'暂不可达'
 $('grade').textContent=last?(slope>0?'+':'')+slope.toFixed(1)+'%':'—'
 $('accessInfo').textContent=route?(route.edges.every(e=>e.accessible)?'全程无障碍通行':'含台阶 · 不适合轮椅'):'请切换站点'
 $('legs').replaceChildren()
 for(const e of route?.edges||[]){
   const li=document.createElement('li')
   li.textContent=e.name+'　'+e.length+' m'
   $('legs').append(li)
 }
 if(!last)$('legs').textContent=route?'当前位置为起点':'无开放路线'
 $('closure').setAttribute('aria-checked',closed)
 $('access').setAttribute('aria-checked',access)
 $('block').style.display=closed?'':'none'
 $('status').textContent=closed?'石阶岭封闭'+(here==='C'?' · 已改走缓坡支线':''):access?'仅无障碍路段可选':'全线开放'
 $('status').classList.toggle('warn',closed)
 drawRoute(route?.edges||[])
}
function choose(id){if(here!==id){here=id;refresh()}}
function zoom(n){
 scale=Math.min(1.6,Math.max(1,Math.round(n*10)/10))
 $('map').style.width=(Math.max(640,$('viewport').clientWidth)*scale)+'px'
 $('factor').textContent=Math.round(scale*100)+'%'
 $('plus').disabled=scale===1.6;$('minus').disabled=scale===1
 center()
}
function center(){
 const wrap=$('viewport'),point=sites.get(here)
 wrap.scrollLeft=point.x*$('map').clientWidth/760-wrap.clientWidth/2
 wrap.scrollTop=point.y*$('map').clientHeight/560-wrap.clientHeight/2
}
for(const [id] of sites){
 const g=$('node'+id)
 g.onfocus=()=>{choose(id);center()}
 g.onclick=()=>{choose(id);g.focus({preventScroll:true})}
 g.onkeydown=e=>{
   if(e.key==='Enter'||e.key===' '){e.preventDefault();choose(id)}
   if(['ArrowRight','ArrowLeft'].includes(e.key)){
     e.preventDefault()
     const keys=[...sites.keys()]
     $('node'+keys[(keys.indexOf(id)+(e.key==='ArrowRight'?1:3))%4]).focus()
   }
 }
}
$('closure').onclick=()=>{closed=!closed;refresh()}
$('access').onclick=()=>{access=!access;refresh()}
$('plus').onclick=()=>zoom(scale+.2)
$('minus').onclick=()=>zoom(scale-.2)
$('reset').onclick=()=>{closed=access=false;here='C';refresh();zoom(1)}
media.onchange=refresh
window.onresize=()=>zoom(scale)
refresh();zoom(1)
