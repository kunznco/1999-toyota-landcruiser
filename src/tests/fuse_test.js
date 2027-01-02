// Run against the loaded _t.html model. Verify each position of the 1999 fuse map against the 1999 list,
// and each link between a 1999 fuse, a part of the 3D model and a wire.
(()=>{
 const T=window.T,$=id=>document.getElementById(id);
 const check=(v,...a)=>{if(!v)throw new Error('Fuse test failed '+a.join(' '))};
 const F=T.Y99.fuses,{fuses,slots}=T.fuseData;
 const label=f=>`#${f.n} · ${f.name} · ${f.amps} A`,flat=s=>s.toUpperCase().replace(/[^A-Z0-9]/g,'');
 const numbers=F.boxes.flatMap(b=>b.rows.flat()).filter(n=>n>0);
 check(numbers.length===53 && new Set(numbers).size===53 && F.list.length===53,'index');
 check(T.fuseFind('#32')[0]===32 && T.fuseFind('OBD')[0]===38 && T.fuseFind('')[0]===1,'find');
 check(T.fuseFind('AHC').length>=3 && [26,37,43].every(n=>T.fuseFind('AHC').includes(n)),'AHC');
 check(T.fuseFind('7.5').includes(1) && T.fuseFind('7.5').includes(30),'decimal');
 check(!T.fuseFind('VGRS').length,'2006 fuse in the map');
 // the pairs of a 2006 and a 1999 fuse: the same name, the same rating, a circuit on both, and each 1999 fuse once
 const pairs=Object.entries(F.same).map(([a,b])=>[+a,b]),old=new Map(pairs.map(([a,b])=>[b,a]));
 check(old.size===pairs.length,'pair twice');
 for(const [a,b] of pairs){
    const x=fuses[a],y=F.list[b-1];
    check(flat(x.name)===flat(y.name) && x.amps===y.amps && !x.blank && y.use,'pair',a,b);
 }
 const same={bay:'bay',kick:'left'},linked=[];
 for(const box of F.boxes){
    T.fuseOpen(box.rows.flat().find(n=>n>0));
    check($('fuseZone').value===box.k,'zone',box.k);
    // the cells of the grid, in the order of the data. A gap is -1, an empty place is 0, and each row has the same length
    const cells=[...$('fuseGrid').children].map(r=>[...r.children].map(c=>c.dataset.n?+c.dataset.n:c.className==='gap'?-1:0));
    const long=Math.max(...box.rows.map(r=>r.length));
    check(JSON.stringify(cells)===JSON.stringify(box.rows.map(r=>[...r,...Array(long-r.length).fill(0)])),'grid',box.k);
    for(const n of box.rows.flat().filter(n=>n>0)){
      const f=F.list[n-1];
      T.fuseShow(n);
      const on=$('fuseGrid').querySelectorAll('[aria-pressed=true]');
      check(on.length===1 && +on[0].dataset.n===n && on[0].textContent===`${n}${f.amps}A`,'position',n);
      check($('fuseName').textContent===label(f) && $('fuseList').value===String(n),'name',n);
      check($('fuseDuty').textContent===box.n+' · '+(f.use||F.none),'use',n);
      check(on[0].classList.contains('none')===!f.use,'no circuit',n);
      const a=old.get(n),want=!!a && !!same[box.k] && slots[same[box.k]].flat().includes(a);
      check($('fuseLocate').hidden===!want && $('fuseNote').hidden===!want,'3D button',n);
      if(want)linked.push(n);
    }
 }
 check(document.documentElement.scrollWidth<=innerWidth+1,'too wide');
 $('fuseClose').click();
 for(const n of linked){
    T.fuseOpen(n);
    $('fuseLocate').click();
    const p=T.sel;
    check(!$('fuseDialog').open && p && p.d.part===T.fuseName(fuses[old.get(n)]),'select',n);
    check(p.o.visible,'hidden',n);
    check(!$('partFuse').hidden,'missing return',n);
    $('partFuse').click();
    check($('fuseDialog').open && $('fuseList').value===String(n),'return',n);
    $('fuseClose').click();
 }
 // the card of each 2006 fuse: a link only when the fuse has a pair
 let cards=0;
 for(const [name,a] of T.fuseParts){
    const p=T.find(name)[0];
    check(p,'part',name);
    check(T.never99(p)===!F.same[a],'a fuse with no pair shows',name);
    T.pick(p);
    check($('partFuse').hidden===!F.same[a],'card',name);
    if(F.same[a]){check($('partFuse').textContent==='Fuse map · '+label(F.list[F.same[a]-1]),'card text',name);cards++}
 }
 T.pick(null);
 // the wires: a button for each paired fuse, and none for the others
 const used=new Set(),box=$('wireFuses');
 for(const list of Object.values(T.WIR))for(const c of Object.values(list))for(const w of c.l){
    const ids=T.fuseIds(w),want=ids.map(a=>F.same[a]).filter(Boolean);
    if(!ids.length)continue;
    T.wirePins(w);
    check([...box.children].map(b=>b.textContent).join()===want.map(n=>'Locate '+label(F.list[n-1])).join() && box.hidden===!want.length,'wire',w.a,w.p);
    for(const n of want)used.add(n);
 }
 T.wirePins(null);
 check(used.size>5 || !Object.keys(T.WIR).length,'wiring links',[...used]);                  // the page has no circuits until there is a 1999 wiring book
 T.inspectView('');
 console.log('Fuse map OK',numbers.length,'positions',linked.length,'with a 3D button',cards,'part cards',used.size,'circuit-linked');
})();
