// Kafka v3 full film — premium glass topic channel (replaces flat belt stripes)
// Motion language (numeric): card entrance 420ms cubic-bezier(.22,1.36,.36,1)
// overshoot ~8%, stagger 90ms; chip pop 300ms cubic-bezier(.34,1.56,.64,1);
// camera push 1.00->1.05/scene ease-in-out; parallax L0 .3 L1 .6 L2 1 L3 1.4.
const SCENES=window.__SCENES__; // [{start,dur,voiceStart,voiceDur,caps:[[t0,t1,text,emph]],title}]
const TOTAL=SCENES[SCENES.length-1].start+SCENES[SCENES.length-1].dur;
const COL={teal:'#0E7C7B',teal2:'#14B8A6',coral:'#F0643C',sky:'#3B9BD4',ink:'#173F3E',gold:'#F2B33D',cream:'#FFF7EA'};
const LANEC=[COL.teal2,COL.coral,COL.sky];
const outBack=p=>{p=clamp(p,0,1);return 1+2.0*Math.pow(p-1,3)+1.0*Math.pow(p-1,2);};
const outCubic=p=>1-Math.pow(1-clamp(p,0,1),3);
function blinkAt(t){const c=t%3.1;return c<.16?Math.sin(c/.16*Math.PI):0;}
function shadow(x,y,w,op){return `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w*.14}" fill="#173F3E" opacity="${op||.14}"/>`;}
function card(x,y,sc,rot,col,op,num,glow){
 let s=`<g transform="translate(${x} ${y}) rotate(${rot||0}) scale(${sc})" opacity="${op==null?1:op}">`;
 if(glow)s+=`<rect x="-46" y="-62" width="92" height="124" rx="14" fill="${col}" opacity=".28"/>`;
 s+=`<rect x="-38" y="-54" width="76" height="108" rx="10" fill="#FFFFFF" stroke="#E3D2B4" stroke-width="3"/>`;
 s+=`<rect x="-38" y="-54" width="76" height="26" rx="10" fill="${col}"/>`;
 s+=`<path d="M-24 -12 H24 M-24 8 H24 M-24 28 H6" stroke="#A9C6C2" stroke-width="7" stroke-linecap="round"/>`;
 if(num!=null)s+=`<circle cx="24" cy="38" r="15" fill="${COL.ink}"/><text x="24" y="45" text-anchor="middle" font-size="19" font-weight="800" fill="#fff" style="direction:ltr">${num}</text>`;
 return s+'</g>';
}
function chip(x,y,w,label,col,p,fs){
 const sc=outBack(p); if(p<=0)return '';
 return `<g transform="translate(${x} ${y}) scale(${sc})" opacity="${clamp(p*2,0,1)}">${shadow(0,34,w*.42,.12)}<rect x="${-w/2}" y="-33" width="${w}" height="66" rx="33" fill="#FFFFFF" stroke="#EADFC6" stroke-width="2"/><circle cx="${w/2-36}" cy="0" r="15" fill="${col}"/><text class="chip" font-size="${fs||28}" x="${w/2-64}" y="10" text-anchor="start">${label}</text></g>`;
}
function readerHead(x,y,col,scan,flip){
 let s=`<g transform="translate(${x} ${y})">`;
 if(scan>0)s+=`<path d="M${flip?30:-30} 0 L${flip?190:-190} ${-44} L${flip?190:-190} 44Z" fill="${col}" opacity="${.13*scan}"/>`;
 s+=`<rect x="-34" y="-40" width="68" height="80" rx="20" fill="#FFFFFF" stroke="${col}" stroke-width="5"/>`;
 s+=`<circle cx="${flip?10:-10}" cy="-8" r="13" fill="${col}"/><circle cx="${flip?10:-10}" cy="-8" r="5" fill="#fff"/>`;
 s+=`<path d="M-18 22 H18" stroke="${col}" stroke-width="6" stroke-linecap="round"/>`;
 s+=`<path d="M0 -40 V-62" stroke="${col}" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="-68" r="8" fill="${COL.gold}"/>`;
 return s+'</g>';
}
// ---- PREMIUM GLASS TOPIC CHANNEL (the belt replacement) ----
// o: {t (scene local), boot 0..1, flow speed, bookmarks:[p..], readers:bool,
//     counter, dim, highlight lane idx or -1, frozen bool, scale}
function channel(o){
 const x=800,y=300,w=1040,h=560; let s='';
 const boot=o.boot==null?1:o.boot;
 s+=`<g opacity="${boot}">`;
 s+=shadow(x+w/2,y+h+34,w*.48,.16);
 // glass panel: layered gradients + rim light + depth edge
 s+=`<rect x="${x+14}" y="${y+18}" width="${w}" height="${h}" rx="42" fill="#0B3547" opacity=".16"/>`;
 s+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="42" fill="url(#glass)" stroke="#FFFFFF" stroke-width="3"/>`;
 s+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="42" fill="none" stroke="#BFE8E2" stroke-width="2" opacity=".8"/>`;
 s+=`<path d="M${x+30} ${y+14} H${x+w-160} Q${x+w-30} ${y+14} ${x+w-24} ${y+70} L${x+120} ${y+150} Q${x+30} ${y+120} ${x+30} ${y+14}Z" fill="#FFFFFF" opacity=".35"/>`;
 // header bar
 s+=`<rect x="${x}" y="${y}" width="${w}" height="92" rx="42" fill="url(#headbar)"/><rect x="${x}" y="${y+52}" width="${w}" height="40" fill="url(#headbar)"/>`;
 s+=`<circle cx="${x+w-58}" cy="${y+46}" r="17" fill="${o.dim?'#8AA5A2':COL.gold}"><animate attributeName="opacity" values="1;.4;1" dur="1.6s" repeatCount="indefinite"/></circle>`;
 s+=`<text x="${x+w-92}" y="${y+58}" text-anchor="start" font-size="34" font-weight="900" fill="#FFFFFF">توبيك الإيصالات</text>`;
 s+=`<text x="${x+w-92}" y="${y+58}" text-anchor="start" font-size="34" font-weight="900" fill="transparent">.</text>`;
 s+=`<text x="${x+150}" y="${y+58}" text-anchor="middle" font-size="25" font-weight="800" fill="#DFF7F3" style="direction:ltr">TOPIC · receipts</text>`;
 // counter dashboard card
 const cnt=o.counter==null?Math.floor(1200+o.t*7):o.counter;
 s+=`<g transform="translate(${x+150} ${y+138})"><rect x="-118" y="-40" width="236" height="80" rx="20" fill="#FFFFFF" opacity=".92" stroke="#EADFC6" stroke-width="2"/><text x="0" y="-8" text-anchor="middle" font-size="20" font-weight="700" fill="${COL.teal}">أحداث محفوظة</text><text x="0" y="28" text-anchor="middle" font-size="34" font-weight="900" fill="${COL.ink}" style="direction:ltr">${cnt.toLocaleString('en-US')}</text></g>`;
 // lanes: numbered slot queues
 for(let l=0;l<3;l++){
  const ly=y+238+l*112, lp=clamp(boot*1.5-l*.22,0,1);
  const hl=o.highlight===l;
  s+=`<g opacity="${lp}" transform="translate(${(1-outCubic(lp))*-60} 0)">`;
  s+=`<rect x="${x+36}" y="${ly-52}" width="${w-72}" height="104" rx="26" fill="${hl?'#FFF3DC':'#FFFFFF'}" opacity="${hl?.95:.62}" stroke="${hl?COL.gold:'#D8ECE8'}" stroke-width="${hl?4:2}"/>`;
  // slot ticks
  for(let i=0;i<10;i++){const sx=x+150+i*82;
   s+=`<rect x="${sx}" y="${ly+34}" width="52" height="7" rx="3.5" fill="${LANEC[l]}" opacity=".30"/>`;
   s+=`<text x="${sx+26}" y="${ly+66}" text-anchor="middle" font-size="16" font-weight="700" fill="#7FA8A4" style="direction:ltr">${l*10+i}</text>`;}
  // flow line with moving dashes (data stream, not belt stripes)
  const dash=o.frozen?0:(o.t*(o.flow||90))%46;
  s+=`<path d="M${x+120} ${ly} H${x+w-150}" stroke="${LANEC[l]}" stroke-width="5" stroke-linecap="round" stroke-dasharray="26 20" stroke-dashoffset="${-dash}" opacity=".55" fill="none"/>`;
  // lane label
  s+=`<g transform="translate(${x+w-78} ${ly})"><rect x="-52" y="-30" width="104" height="60" rx="18" fill="${LANEC[l]}"/><text x="0" y="9" text-anchor="middle" font-size="24" font-weight="900" fill="#fff" style="direction:ltr">P${l}</text></g>`;
  // receipt cards flowing with glow trails
  for(let i=0;i<4;i++){
   let p=o.frozen?(.18+i*.24):(((o.t*(o.flow||.055))+(i*.27)+(l*.11))%1);
   const cx=x+170+p*(w-380), bob=Math.sin(o.t*3+p*12+l)*4;
   // glow trail
   s+=`<path d="M${cx-120} ${ly+bob} H${cx-30}" stroke="${LANEC[l]}" stroke-width="16" stroke-linecap="round" opacity=".16"/>`;
   s+=card(cx,ly+bob,.80,Math.sin(o.t*2.4+i)*3,LANEC[l],o.dim?.55:1,l*10+Math.floor(p*10),true);
  }
  // offset bookmark flag
  if(o.bookmarks&&o.bookmarks[l]!=null){
   const bx=x+170+o.bookmarks[l]*(w-380);
   s+=`<g transform="translate(${bx} ${ly-58})"><path d="M0 0 V64" stroke="${COL.ink}" stroke-width="5" stroke-linecap="round"/><path d="M0 0 H64 L50 17 L64 34 H0Z" fill="${COL.gold}"/><text x="30" y="24" text-anchor="middle" font-size="17" font-weight="900" fill="${COL.ink}" style="direction:ltr">${Math.floor(o.bookmarks[l]*10)}</text></g>`;
  }
  s+='</g>';
 }
 if(o.readers){
  s+=readerHead(x+92,y+238,LANEC[0],.8,true);
  s+=readerHead(x+92,y+462,LANEC[2],.8,true);
 }
 if(o.dim)s+=`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="42" fill="#173F3E" opacity=".28"/>`;
 s+='</g>';
 return s;
}
function nodeBox(x,y,w,label,sub,col,p,dark){
 const sc=outBack(p); if(p<=0)return '';
 return `<g transform="translate(${x} ${y}) scale(${sc})" opacity="${clamp(p*2,0,1)}">${shadow(0,58,w*.44,.13)}<rect x="${-w/2}" y="-62" width="${w}" height="124" rx="26" fill="${dark?'#5A6E6C':'#FFFFFF'}" stroke="${dark?'#42534F':'#EADFC6'}" stroke-width="3"/><rect x="${-w/2}" y="-62" width="${w}" height="16" rx="8" fill="${dark?'#42534F':col}"/><text x="0" y="2" text-anchor="middle" font-size="33" font-weight="900" fill="${dark?'#D8E2E0':COL.ink}">${label}</text><text x="0" y="38" text-anchor="middle" font-size="21" font-weight="700" fill="${dark?'#A9BCB8':COL.teal}" style="direction:ltr">${sub}</text></g>`;
}
function phone(x,y,sc,rot,content){
 return `<g transform="translate(${x} ${y}) rotate(${rot||0}) scale(${sc})">${shadow(0,300,120,.15)}<rect x="-130" y="-270" width="260" height="540" rx="44" fill="#173F3E"/><rect x="-114" y="-238" width="228" height="476" rx="30" fill="#F2FBF9"/><rect x="-40" y="-262" width="80" height="14" rx="7" fill="#0B3547"/>${content}</g>`;
}
function stampCheck(x,y,p,col,label){
 if(p<=0)return '';const sc=lerp(2.2,1,outCubic(p));
 return `<g transform="translate(${x} ${y}) scale(${sc}) rotate(-8)" opacity="${clamp(p*2,0,1)}"><circle r="72" fill="#FFFFFF" opacity=".92"/><circle r="72" fill="none" stroke="${col}" stroke-width="13"/><path d="M-38 2 l26 28 l52-58" stroke="${col}" stroke-width="17" fill="none" stroke-linecap="round" stroke-linejoin="round"/>${label?`<text y="112" text-anchor="middle" font-size="30" font-weight="900" fill="${col}">${label}</text>`:''}</g>`;
}
// ---------- background world (L0/L1, background-motion loops) ----------
function background(t,dim){
 let s=`<rect width="1920" height="1080" fill="url(#bg)"/>`;
 s+=`<circle cx="1720" cy="140" r="260" fill="#FFE3B3" opacity=".45"/>`;
 s+=`<circle cx="240" cy="180" r="150" fill="#DFF3F5" opacity=".6"/>`;
 // arched window left, light breathing
 const br=.92+.08*Math.sin(t*.7);
 s+=`<path d="M60 980 V400 Q60 150 290 150 Q520 150 520 400 V980Z" fill="#F7DCB9"/>`;
 s+=`<rect x="118" y="232" width="344" height="452" rx="26" fill="#DFF3F5" opacity="${br}"/>`;
 s+=`<path d="M118 458 H462 M290 232 V684" stroke="#FFF" stroke-width="15"/>`;
 s+=`<circle cx="392" cy="330" r="42" fill="#FFD98A" opacity="${.8*br}"/>`;
 // wall clock: second hand steps 6deg/s with overshoot settle (background-motion)
 const sec=Math.floor(t), frac=t-sec, settle=frac<.18?Math.sin(frac/.18*Math.PI)*1.6:0;
 const secA=(sec%60)*6-90+settle, minA=-55+t*.12;
 s+=`<g><circle cx="736" cy="182" r="46" fill="#fff" stroke="#B98A5A" stroke-width="12"/>`;
 for(let i=0;i<12;i++){const a=i*30*D;s+=`<path d="M${736+Math.cos(a)*34} ${182+Math.sin(a)*34} L${736+Math.cos(a)*40} ${182+Math.sin(a)*40}" stroke="#173F3E" stroke-width="6"/>`;}
 s+=`<path d="M736 182 L${736+Math.cos(minA*D)*26} ${182+Math.sin(minA*D)*26}" stroke="#173F3E" stroke-width="9" stroke-linecap="round"/><path d="M736 182 L${736+Math.cos(secA*D)*36} ${182+Math.sin(secA*D)*36}" stroke="#F0643C" stroke-width="5" stroke-linecap="round"/><circle cx="736" cy="182" r="6" fill="#173F3E"/></g>`;
 // shelf + books right-top, plant FG left (parallax planes)
 s+=`<ellipse cx="960" cy="992" rx="940" ry="64" fill="#F0D3AC"/>`;
 s+=`<path d="M0 940 H1920" stroke="#E4C491" stroke-width="4" opacity=".6"/>`;
 const sw=Math.sin(t*1.3)*2.6, sw2=Math.sin(t*1.3+1.4)*3.4;
 s+=`<g transform="rotate(${sw} 120 990)"><path d="M96 990 q6-150 -44-226 M118 990 q36-170 120-238 M108 990 q-4-180 56-288" stroke="#2E9E7B" stroke-width="16" fill="none" stroke-linecap="round"/><ellipse cx="50" cy="740" rx="50" ry="23" fill="#35B58A" transform="rotate(-35 50 740)"/><ellipse cx="242" cy="730" rx="54" ry="24" fill="#2E9E7B" transform="rotate(30 242 730)"/><ellipse cx="168" cy="680" rx="52" ry="23" fill="#43C79A"/></g>`;
 s+=`<g transform="rotate(${sw2} 1860 990)" opacity=".85"><path d="M1846 990 q-8-120 34-196 M1864 990 q-34-140 -104-200" stroke="#2E9E7B" stroke-width="14" fill="none" stroke-linecap="round"/><ellipse cx="1886" cy="776" rx="44" ry="20" fill="#35B58A" transform="rotate(32 1886 776)"/><ellipse cx="1752" cy="772" rx="46" ry="21" fill="#43C79A" transform="rotate(-28 1752 772)"/></g>`;
 // dust/light particles drifting
 for(let i=0;i<14;i++){const px=(i*173+t*(9+i%5*3))%1920, py=180+((i*97)%640)+Math.sin(t*.8+i)*16;
  s+=`<circle cx="${px}" cy="${py}" r="${3+(i%3)*1.6}" fill="#F2B33D" opacity="${.18+.14*Math.sin(t*1.7+i*2)}"/>`;}
 if(dim>0)s+=`<rect width="1920" height="1080" fill="#173F3E" opacity="${dim*.34}"/>`;
 return s;
}
// ---------- hero pose director ----------
function heroState(idx,lt,dur,t){
 // pose targets [handF,handB,emotion,gaze,lean,headTilt,grip,px]
 const P={
  hold:[[668,392],[330,652],.05,[6,-2],3,-6,true,440],
  phone:[[700,470],[350,650],.35,[6,3],5,4,false,440],
  tangled:[[640,330],[300,420],.1,[0,-3],-3,-4,false,440],
  freeze:[[620,520],[340,660],.08,[7,1],2,2,true,450],
  place:[[812,618],[500,660],.85,[7,4],11,8,true,590],
  point:[[880,420],[470,640],1,[-2,-1],-2,3,false,500],
  sort:[[860,520],[480,620],.95,[6,3],6,6,false,520],
  watch:[[820,470],[470,650],.9,[7,0],0,2,false,490],
  nod:[[800,500],[480,640],1,[6,2],3,6,false,500],
  walk:[[760,560],[470,640],.95,[7,2],7,4,false,470],
  fix:[[820,560],[500,620],.9,[6,4],8,7,false,520],
  calm:[[790,640],[490,660],.8,[5,2],4,4,false,540],
  merge:[[760,520],[560,540],.95,[0,3],5,6,false,520],
  celeb:[[806,268],[452,560],1,[0,-1],-3,-2,false,500]};
 const keys=['hold','phone','tangled','freeze','place','point','sort','watch','nod','walk','fix','calm','merge','celeb'];
 const cur=P[keys[idx]], prev=P[keys[Math.max(0,idx-1)]];
 const tr=outCubic(clamp(lt/.55,0,1)); // cut on action: settle 550ms
 const L=(a,b)=>lerp(a,b,tr);
 let px=L(prev[7],cur[7]), py=600+Math.sin(t*2.1)*2.4;
 let footF=[px+46,952],footB=[px-42,952],sF=0,sB=0;
 const walking=(idx===9&&lt>.4&&lt<dur-.6)||(idx===4&&lt<1.1);
 if(walking){
  const wt=idx===9?lt-.4:lt, ph=wt*2.1;
  px+=idx===9?Math.min(120,wt*26):0;
  py-=Math.abs(Math.sin(ph*Math.PI))*9;
  footF=[px+46+Math.sin(ph*Math.PI*2)*54,952-Math.max(0,Math.sin(ph*Math.PI*2+1.2))*46];
  footB=[px-42-Math.sin(ph*Math.PI*2)*54,952-Math.max(0,-Math.sin(ph*Math.PI*2+1.2))*46];
  sF=Math.sin(ph*Math.PI*2)*-13; sB=Math.sin(ph*Math.PI*2)*11;
 }
 // gesture micro-motion: reset ~every 2s, never still
 const g=Math.sin(lt*2.6)*16, g2=Math.cos(lt*2.2)*12;
 const handF=[L(prev[0][0],cur[0][0])+ (idx===13?Math.sin(lt*5)*10:g*.7), L(prev[0][1],cur[0][1])+g2];
 const handB=[L(prev[1][0],cur[1][0])-g*.4, L(prev[1][1],cur[1][1])+Math.sin(lt*2.3+2)*10];
 // gaze saccade before head: gaze leads, headTilt lags via slower tr
 return {pelvis:[px,py],lean:L(prev[4],cur[4])+Math.sin(t*1.6)*.7,
  headTilt:L(prev[5],cur[5])+Math.sin(t*1.25)*1.6,
  gaze:cur[3],blink:blinkAt(t),emotion:L(prev[2],cur[2]),
  handF,handB,footF,footB,shoeAngF:sF,shoeAngB:sB,grip:cur[6]&&(lt>.3||idx===0)};
}
// ---------- per-scene MG ----------
function sceneMG(idx,lt,dur,t){
 let s=''; const p=lt/dur;
 if(idx===0){ // دخلة: frozen card mid-lane + ?
  s+=channel({t:lt,boot:outCubic(lt/.8),frozen:true,bookmarks:[.42,null,null],counter:0});
  const q=1+.16*Math.sin(lt*4.4);
  s+=`<g transform="translate(742 360) scale(${q}) rotate(${Math.sin(lt*3)*6})"><circle r="58" fill="${COL.coral}"/><text y="30" text-anchor="middle" font-size="84" font-weight="900" fill="#fff">؟</text></g>`;
  s+=chip(1320,205,520,'إيصال واحد… ومصيره؟',COL.coral,seg(lt,.3,.75));
 }
 if(idx===1){ // phone prints receipt, danger icons
  const tap=seg(lt,.5,.9), pr=seg(lt,1.0,2.6);
  let inner=`<text x="0" y="-168" text-anchor="middle" font-size="30" font-weight="900" fill="${COL.ink}">فاتورة أحمد</text>`;
  inner+=`<circle cx="0" cy="-70" r="52" fill="${COL.teal2}"/><text y="-48" text-anchor="middle" font-size="52" font-weight="900" fill="#fff" style="direction:ltr">EGP</text>`;
  inner+=`<rect x="-78" y="24" width="156" height="58" rx="29" fill="${tap>.5?COL.teal:COL.coral}"/><text y="63" text-anchor="middle" font-size="29" font-weight="900" fill="#fff">${tap>.5?'اتدفعت ✓':'ادفع دلوقتي'}</text>`;
  inner+=`<path d="M-60 130 H60 M-60 162 H60 M-60 194 H18" stroke="#A9C6C2" stroke-width="10" stroke-linecap="round"/>`;
  s+=phone(1080,600,.88,-3+Math.sin(lt*1.8)*1.6,inner);
  // receipt printing out of phone top, growing
  const rp=outCubic(pr);
  s+=`<g transform="translate(1080 ${352-rp*118}) scale(${.7+rp*.55}) rotate(${Math.sin(lt*6)*2*(1-rp)})" opacity="${pr>0?1:0}"><rect x="-62" y="-92" width="124" height="${60+rp*120}" rx="10" fill="#fff" stroke="#E3D2B4" stroke-width="4"/><path d="M-40 -58 H40 M-40 -26 H40 M-40 6 H12" stroke="#9DB8B5" stroke-width="9" stroke-linecap="round"/><circle cx="34" cy="42" r="16" fill="${COL.coral}"/></g>`;
  s+=chip(1560,400,430,'خطر: يضيع',COL.coral,seg(lt,3.2,3.7));
  s+=chip(1560,510,430,'خطر: يتبعت مرتين',COL.sky,seg(lt,4.4,4.9));
  s+=nodeBox(1560,700,380,'مصلحة الضرايب','Tax Authority',COL.teal,seg(lt,2.2,2.8));
 }
 if(idx===2){ // spaghetti systems
  const nodes=[[980,360,'فوترة','Billing',COL.teal2],[1420,320,'دفع','Payments',COL.coral],[1680,560,'ضرايب','Tax',COL.sky],[1120,720,'رسايل','SMS / Email',COL.gold]];
  const grow=seg(lt,.6,3.4);
  for(let i=0;i<nodes.length;i++)for(let j=i+1;j<nodes.length;j++){
   const a=nodes[i],b=nodes[j], mx=(a[0]+b[0])/2+Math.sin(i*3+j*5+lt*1.4)*130, my=(a[1]+b[1])/2+Math.cos(i*4+j*2)*120;
   const ex=lerp(a[0],b[0],grow),ey=lerp(a[1],b[1],grow);
   s+=`<path d="M${a[0]} ${a[1]} Q${mx} ${my} ${ex} ${ey}" stroke="${[COL.teal2,COL.coral,COL.sky][(i+j)%3]}" stroke-width="7" fill="none" stroke-linecap="round" stroke-dasharray="16 12" stroke-dashoffset="${-lt*60}" opacity=".75"/>`;
  }
  nodes.forEach((n,i)=>{s+=nodeBox(n[0],n[1],330,n[2],n[3],n[4],seg(lt,.2+i*.35,.7+i*.35));});
  // tangled cables around hero
  for(let i=0;i<3;i++){s+=`<path d="M${360+i*70} ${430+i*90} q180 ${-70+i*60} 330 ${30-i*40} q-160 90 -300 20" stroke="${LANEC[i]}" stroke-width="9" fill="none" stroke-linecap="round" opacity=".8" stroke-dasharray="20 14" stroke-dashoffset="${-lt*80}"/>`;}
  s+=chip(1330,880,560,'كل نظام يكلّم كل نظام = سباجيتي',COL.coral,seg(lt,5.4,6.0),27);
 }
 if(idx===3){ // node outage
  const out=seg(lt,1.2,1.7);
  s+=nodeBox(960,470,360,'فوترة','Billing',COL.teal2,seg(lt,0,.5));
  s+=nodeBox(1420,470,360,'ضرايب','Tax',COL.sky,seg(lt,.15,.65),out>.5);
  const tp=seg(lt,.4,1.25), tx=lerp(1160,1245,outCubic(tp));
  s+=card(tx,470+Math.sin(lt*7)*3*(1-out),.85,Math.sin(lt*5)*4,COL.coral,1,7,true);
  if(out>0){s+=`<g opacity="${out}"><path d="M1245 400 l70 140 M1315 400 l-70 140" stroke="${COL.coral}" stroke-width="16" stroke-linecap="round"/></g>`;
   const q=1+.14*Math.sin(lt*4);
   s+=`<g transform="translate(1280 300) scale(${q})"><circle r="50" fill="${COL.coral}"/><text y="26" text-anchor="middle" font-size="72" font-weight="900" fill="#fff">؟</text></g>`;}
  s+=chip(1190,740,640,'تضيع؟ ولا تتبعت تاني؟',COL.coral,seg(lt,2.6,3.1));
 }
 if(idx===4){ // Kafka channel boots
  s+=channel({t:lt,boot:outCubic(seg(lt,.5,1.6)),flow:.055,bookmarks:[.3,.55,.2],counter:Math.floor(seg(lt,.5,3)*1280)});
  s+=chip(1320,205,620,'كافكا = سجلّ أحداث حيّ',COL.teal,seg(lt,1.2,1.7));
 }
 if(idx===5){ // Producer -> Topic
  s+=channel({t:lt,boot:1,flow:.06,bookmarks:[.35,.6,.25]});
  s+=nodeBox(1010,205,400,'بروديوسر','Producer · يبعت',COL.teal2,seg(lt,.2,.7));
  const ap=seg(lt,1.4,2.2);
  s+=`<path d="M1230 205 H${lerp(1230,1420,outCubic(ap))}" stroke="${COL.teal}" stroke-width="12" stroke-linecap="round" stroke-dasharray="4 26" stroke-dashoffset="${-lt*90}"/>`;
  if(ap>=1)s+=`<path d="M1420 205 l-34 -20 v40Z" fill="${COL.teal}"/>`;
  s+=chip(1580,205,430,'توبيك: قناة الإيصالات',COL.coral,seg(lt,2.0,2.5),27);
  // event card flying producer->channel
  const fp=((lt-2.4)%2.2)/2.2;
  if(lt>2.4){const fx=lerp(1010,1150,outCubic(fp)),fy=lerp(300,520,fp*fp)+Math.sin(fp*Math.PI)*-70;
   s+=card(fx,fy,.7,fp*14-7,COL.teal2,fp<.92?1:0,3,true);}
 }
 if(idx===6){ // partitions + key sort
  s+=channel({t:lt,boot:1,flow:.045,bookmarks:[.4,.65,.3],highlight:Math.floor(lt*1.2)%3});
  // key cards flying to lanes by colour
  for(let i=0;i<3;i++){const fp=clamp(((lt-.6-i*.55)%2.6)/1.1,0,1);
   if(lt>.6+i*.55){const fx=lerp(860,1180,outCubic(fp)),fy=lerp(215,538+i*112,fp)+Math.sin(fp*Math.PI)*-60;
    s+=`<g transform="translate(${fx} ${fy}) rotate(${-14+fp*14})" opacity="${fp<.95?1:0}"><circle cx="-26" cy="0" r="24" fill="none" stroke="${LANEC[i]}" stroke-width="13"/><path d="M-6 0 H58 M34 0 V26 M56 0 V20" stroke="${LANEC[i]}" stroke-width="13" stroke-linecap="round"/></g>`;}}
  s+=chip(1320,205,680,'مفتاح العميل = ترتيب مضمون',COL.sky,seg(lt,2.4,2.9),28);
 }
 if(idx===7){ // consumers two speeds
  s+=channel({t:lt,boot:1,flow:.07,readers:true,bookmarks:[.72,.45,.6]});
  // speed gauges
  [[1150,'فريق الضرايب','سريع',.85,COL.teal2],[1560,'فريق الرسايل','على مهله',.35,COL.sky]].forEach((g,i)=>{
   const gp=seg(lt,.5+i*.6,1.1+i*.6); if(gp<=0)return;
   const ang=lerp(-120,120,g[3]*(0.9+0.1*Math.sin(lt*2.4+i*2)));
   s+=`<g transform="translate(${g[0]} 205) scale(${outBack(gp)})"><rect x="-185" y="-62" width="370" height="124" rx="28" fill="#fff" stroke="#EADFC6" stroke-width="2"/><path d="M-120 34 A64 64 0 0 1 8 34" stroke="#D8ECE8" stroke-width="16" fill="none" stroke-linecap="round"/><path d="M-56 34 L${-56+Math.cos((ang-90)*D)*54} ${34+Math.sin((ang-90)*D)*54}" stroke="${g[4]}" stroke-width="9" stroke-linecap="round"/><circle cx="-56" cy="34" r="10" fill="${COL.ink}"/><text x="158" y="-6" text-anchor="start" font-size="28" font-weight="900" fill="${COL.ink}">${g[1]}</text><text x="158" y="32" text-anchor="start" font-size="23" font-weight="700" fill="${g[4]}">كونسيومر · ${g[2]}</text></g>`;
  });
 }
 if(idx===8){ // offset bookmark + resume
  const fall=seg(lt,2.2,2.7), back=seg(lt,3.6,4.4);
  const bm=.62, readerP=fall<1?lerp(.62,.8,seg(lt,0,2.2)):lerp(.8,bm,outCubic(back));
  s+=channel({t:lt,boot:1,flow:fall>0&&back<1?0:.05,frozen:fall>0&&back<1,bookmarks:[bm,.45,.6]});
  const rx=800+170+readerP*(1040-380);
  const ry=538+ (fall>0&&back<1? Math.sin(seg(lt,2.2,3.0)*Math.PI)*26:0);
  s+=readerHead(rx,ry-96,COL.teal2,back>=1?.9:.3,false);
  if(fall>0&&back<1)s+=chip(1320,205,560,'وقع؟ يرجع يكمل من الأوفست',COL.gold,seg(lt,2.8,3.3),28);
  else s+=chip(1320,205,520,'الأوفست = علامة مكان القراية',COL.teal,seg(lt,.4,.9),28);
 }
 if(idx===9){ // WE journey 4 stations
  const st=[['فوترة','Billing',COL.teal2],['كافكا','Kafka log',COL.coral],['صيغة الضرايب','Transform',COL.sky],['المنصة','Platform',COL.gold]];
  const jp=seg(lt,.5,dur-1.2);
  s+=`<path d="M820 620 H1780" stroke="#BFE8E2" stroke-width="14" stroke-linecap="round"/><path d="M820 620 H${lerp(820,1780,outCubic(jp))}" stroke="${COL.teal2}" stroke-width="14" stroke-linecap="round" stroke-dasharray="2 30" stroke-dashoffset="${-lt*110}"/>`;
  st.forEach((n,i)=>{const x=900+i*280, lit=jp>=i/3.4;
   s+=nodeBox(x,470,262,n[0],n[1],n[2],seg(lt,.2+i*.4,.7+i*.4));
   s+=`<circle cx="${x}" cy="620" r="${lit?26:16}" fill="${lit?n[2]:'#D8ECE8'}" stroke="#fff" stroke-width="6"/>`;
   if(lit)s+=`<text x="${x}" y="700" text-anchor="middle" font-size="26" font-weight="900" fill="${n[2]}">✓</text>`;});
  const tx=lerp(860,1740,outCubic(jp));
  s+=card(tx,560+Math.sin(lt*5)*6,.8,Math.sin(lt*4)*4,COL.coral,1,1,true);
  s+=chip(1300,240,600,'رحلة الإيصال في WE',COL.teal,seg(lt,.3,.8));
  s+=chip(1300,820,760,'فوترة ← كافكا ← صيغة الضرايب ← المنصة',COL.sky,seg(lt,3.4,3.9),27);
 }
 if(idx===10){ // accept / reject
  const acc=seg(lt,1.0,1.5), rej=seg(lt,4.6,5.2);
  s+=card(1020,500,2.1,-4,COL.teal2,1,1,true);
  s+=stampCheck(1090,430,acc,COL.teal,'اتقبل ✓');
  let inner=`<rect x="-92" y="-190" width="184" height="150" rx="24" fill="#E6F6F2"/><text x="0" y="-128" text-anchor="middle" font-size="25" font-weight="900" fill="${COL.ink}">رسالة للعميل</text><text x="0" y="-86" text-anchor="middle" font-size="22" font-weight="700" fill="${COL.teal}">لينك الإيصال جاهز</text><path d="M-58 -52 H58" stroke="${COL.sky}" stroke-width="9" stroke-linecap="round"/>`;
  inner+=`<circle cx="76" cy="-196" r="24" fill="${COL.coral}"/><text y="-186" x="76" text-anchor="middle" font-size="26" font-weight="900" fill="#fff" style="direction:ltr">1</text>`;
  s+=phone(1450,560,.8,3,inner);
  if(rej>0){ // single red card loops back
   const lp=seg(lt,5.2,7.4), lx=lerp(1020,760,Math.sin(lp*Math.PI)), ly=lerp(760,860,lp)+Math.sin(lp*Math.PI)*-40;
   s+=card(1020,790,1.05,3,COL.coral,1,2,false);
   s+=`<g opacity="${rej}"><circle cx="1020" cy="790" r="58" fill="none" stroke="${COL.coral}" stroke-width="12"/><path d="M980 750 L1060 830" stroke="${COL.coral}" stroke-width="12" stroke-linecap="round"/></g>`;
   s+=chip(1450,880,560,'اترفض؟ يتصلّح هو بس… مش الكل',COL.coral,seg(lt,5.6,6.1),27);
  }
 }
 if(idx===11){ // outage hold + resume (dim handled globally)
  const down=seg(lt,.8,1.4), up=seg(lt,dur-2.6,dur-1.8);
  const frozen=down>0&&up<1;
  s+=channel({t:lt,boot:1,flow:.05,frozen,dim:frozen,bookmarks:[.5,.66,.38],counter:4213});
  // fast clock badge
  const ca=lt*(frozen?260:30);
  s+=`<g transform="translate(1320 205)"><rect x="-300" y="-52" width="600" height="104" rx="52" fill="#fff" stroke="#EADFC6" stroke-width="2"/><circle cx="238" cy="0" r="36" fill="#FFF7EA" stroke="#B98A5A" stroke-width="8"/><path d="M238 0 L${238+Math.cos((ca-90)*D)*26} ${Math.sin((ca-90)*D)*26}" stroke="${COL.coral}" stroke-width="6" stroke-linecap="round"/><text x="186" y="12" text-anchor="start" font-size="30" font-weight="900" fill="${COL.ink}">${frozen?'المنصة واقعة… والأحداث محفوظة':'رجعت! نكمّل من نفس النقطة'}</text></g>`;
 }
 if(idx===12){ // dedupe merge
  const mg=seg(lt,3.2,4.6), e=outCubic(mg);
  const ax=lerp(1080,1300,e), bx=lerp(1520,1300,e);
  s+=card(ax,520,2.0,-6*(1-e),COL.sky,1,5,true);
  s+=card(bx,520,2.0,6*(1-e),COL.coral,1-mg*.85,5,true);
  if(mg>0)s+=`<circle cx="1300" cy="520" r="${60+Math.sin(lt*6)*8}" fill="none" stroke="${COL.gold}" stroke-width="8" opacity="${mg*(1-mg)*2.4}"/>`;
  s+=stampCheck(1300,520,seg(lt,4.7,5.2),COL.teal,'نتيجة واحدة ✓');
  s+=chip(1300,240,700,'آيدمبوتنت: نفس الإيصال مرتين = مرة',COL.teal,seg(lt,1.2,1.7),28);
  s+=chip(1300,840,620,'إعادة المحاولة آمنة',COL.sky,seg(lt,5.6,6.1));
 }
 if(idx===13){ // closing lockup
  s+=channel({t:lt,boot:1,flow:.06,readers:true,bookmarks:[.85,.8,.9],counter:4214});
  s+=stampCheck(1640,205,seg(lt,2.2,2.7),COL.teal,'');
  s+=chip(1150,205,640,'مش بالحظ… بالسجلّ ✓',COL.teal,seg(lt,2.6,3.1));
  const done=['أحمد دفع','الإيصال وصل','كل حدث له مكان','كل نظام له دوره'];
  done.forEach((d,i)=>{const dp=seg(lt,3.6+i*.55,4.1+i*.55); if(dp<=0)return;
   s+=`<g transform="translate(${880+i*0} ${0})" opacity="${dp}"></g>`;
   s+=chip(1320,905,0,'',COL.teal,0); // placeholder no-op
  });
  // completed list bottom-left of channel
  done.forEach((d,i)=>{const dp=seg(lt,3.6+i*.55,4.1+i*.55); if(dp<=0)return;
   const x=905+(i%2)*470,y=918+Math.floor(i/2)*0;
   s+=`<g transform="translate(${x} 918) scale(${outBack(dp)})" opacity="${clamp(dp*2,0,1)}"><rect x="-215" y="-30" width="430" height="60" rx="30" fill="#fff" stroke="#EADFC6" stroke-width="2"/><circle cx="178" cy="0" r="19" fill="${COL.teal2}"/><path d="M168 0 l7 8 l14-16" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/><text x="148" y="9" text-anchor="start" font-size="25" font-weight="800" fill="${COL.ink}">${d}</text></g>`;
  });
 }
 return s;
}
const TITLES=['إيصال واحد… لو ضاع في السكة؟','فاتورة أحمد لازم توصل','المشكلة: سباجيتي أنظمة','ولو نظام وقع في النص؟','هنا بييجي كافكا','بروديوسر ← توبيك','بارتيشنز: طوابير مرتّبة','كونسيومر: كل فريق وسرعته','الأوفست: فاكر وقف فين','رحلة الإيصال في WE','اتقبل؟ اترفض؟','المنصة وقعت ساعة؟','آيدمبوتنت: نتيجة واحدة','مش بالحظ… بالسجلّ'];
window.seek=function(t){
 let idx=SCENES.findIndex(sc=>t>=sc.start&&t<sc.start+sc.dur);
 if(idx<0)idx=t<0?0:SCENES.length-1;
 const sc=SCENES[idx], lt=t-sc.start;
 // camera: slow push per scene + whip feel at cut (scale pulse), parallax via layers
 const cam=1+ .045*outCubic(lt/sc.dur) + (lt<.38?Math.sin(lt/.38*Math.PI)*.012:0);
 const dim=idx===11? seg(lt,.8,1.4)*(1-seg(lt,sc.dur-2.6,sc.dur-1.8)) : idx===3? seg(lt,1.2,1.8)*.55 : 0;
 let s=`<g transform="translate(960 540) scale(${cam}) translate(-960 -540)">`;
 s+=`<g transform="translate(${Math.sin(t*.5)*-6} 0)">${background(t,dim)}</g>`;
 s+=sceneMG(idx,lt,sc.dur,t);
 s+=hero(heroState(idx,lt,sc.dur,t));
 s+='</g>';
 // title (L4) top-right RTL, pop with overshoot
 const tp=outBack(seg(lt,.05,.5));
 s+=`<g transform="translate(1852 96) scale(${tp})" opacity="${clamp(seg(lt,.05,.4)*2,0,1)}"><text class="title" x="0" y="0" text-anchor="start">${TITLES[idx]}</text></g>`;
 s+=`<text class="small" x="1852" y="44" text-anchor="start">الإيصال الإلكتروني في WE · كافكا</text>`;
 // progress dots
 for(let i=0;i<14;i++)s+=`<circle cx="${760+i*30}" cy="52" r="${i===idx?10:6}" fill="${i<=idx?COL.teal2:'#D8C7AC'}"/>`;
 // captions: clean pill, 1-3 words, coral emphasis word
 const cap=sc.caps.find(c=>t>=c[0]&&t<c[1]);
 if(cap){
  const words=cap[2].split(' ');
  const html=words.map(w=>w===cap[3]?`<tspan fill="${COL.coral}">${w}</tspan>`:w).join(' ');
  const wdt=Math.max(340,cap[2].length*27+90);
  const pop=outBack(clamp((t-cap[0])/.22,0,1));
  s+=`<g transform="translate(960 1006) scale(${pop})"><rect x="${-wdt/2}" y="-42" width="${wdt}" height="84" rx="42" fill="#FFFFFF" opacity=".96"/><rect x="${-wdt/2}" y="-42" width="${wdt}" height="84" rx="42" fill="none" stroke="#EADFC6" stroke-width="2"/><text class="cap" x="0" y="15" text-anchor="middle">${html}</text></g>`;
 }
 document.getElementById('dyn').innerHTML=s;
};
window.__TOTAL__=TOTAL;
