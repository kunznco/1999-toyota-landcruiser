// Run after the model loads in the _t.html test build.
(() => {
  const {PIN,pinLinks,plugUnits,partPins,pinOpen,WIR,WU,parts}=window.T;
  if(!Object.keys(PIN).length){console.log('Connectors: the page has none until there is a 1999 wiring book');return;}
  const $=key=>document.getElementById(key);
  function check(v,...a){if(!v)throw new Error('Connector test failed '+a.join(' '));}
  const set=(text)=>{const input=$('pinFilter');input.value=text;input.oninput();};
  let variants=0, faces=0, positions=0, mapped=0;
  pinOpen('D7-4');
  check($('pinDialog').open,'failed to open');
  check($('pinCurrent').textContent==='D7-4','pin reference');
  check($('pinFaces').querySelectorAll('button').length===16,'DLC3 positions');
  const v=[...$('pinFaces').querySelectorAll('button')];
  const pin=n=>v.find(b=>b.textContent===String(n)).style;
  check(parseFloat(pin(1).left)>parseFloat(pin(8).left)&&parseFloat(pin(1).top)>parseFloat(pin(9).top),'DLC3 orientation');
  set('id3');check($('pinMessage').querySelectorAll('button').length===2,'id3 ambiguous');
  set('Id3');check($('pinCodes').value==='Id3','case-sensitive Id3');
  set('ID3');check($('pinCodes').value==='ID3','case-sensitive ID3');
  set('bm4');check($('pinFit').classList.contains('warn'),'build split');
  set('BM2');check(!$('pinCaution').hidden,'seat caution');
  set('D7-46');check($('pinCurrent').textContent.startsWith('No '),'absent cavity');
  for(const [code,a] of Object.entries(PIN)){
    pinOpen(code);
    const group=$('pinVariant');
    check(group.options.length===a.length,code,'variants');
    for(let i=0;i<a.length;i++){
      variants++;
      if(i){group.value=String(i);group.onchange();}
      const boards=[...$('pinFaces').querySelectorAll('.pinBoard')];
      check(boards.length===a[i].length-2,code,'faces');
      for(let k=0;k<boards.length;k++){
        faces++;
        const pins=a[i][k+2],buttons=[...boards[k].children];
        check(buttons.length===pins.length,code,k,'pin count');
        for(let j=0;j<pins.length;j++){
          positions++;
          const b=buttons[j];
          check(b.textContent===String(pins[j][0]),code,j,'terminal label');
          check(Number.isFinite(parseFloat(b.style.left))&&Number.isFinite(parseFloat(b.style.top)),code,'finite layout');
        }
        if(!buttons.length)continue;
        const button=buttons[buttons.length-1];button.click();
        check(button.getAttribute('aria-pressed')==='true',code,'selection');
      }
    }
  }
  for(const [ref,links] of pinLinks){
    const [code,n]=ref.split('-');
    check(PIN[code].some(a=>a[2].some(v=>String(v[0])===n)),ref,'unlisted terminal');
    check(links.every(({sys,c,i,w})=>WIR[sys][c].l[i]===w),ref,'circuit link');
  }
  for(const [part,codes] of Object.entries(plugUnits)){
    for(const code of codes)check(Object.hasOwn(PIN,code),part,code);
  }
  for(const p of parts){
    partPins(p);
    if(!$('partPlugs').hidden)mapped++;
  }
  check(mapped>100,'part coverage',mapped);
  for(let i=1;i<=8;i++){
    check(WU['C'+i][2]==='coil'+i && WU['I'+i][2]==='inj'+i,'cylinder',i);
  }
  pinOpen('E5-21');
  check($('pinRelated').querySelector('button'),'missing THW link');
  check(!$('pinPart').hidden,'model cross-link');
  $('pinClose').click();
  check(!$('pinDialog').open,'close');
  console.log('Pins OK',Object.keys(PIN).length,'codes',variants,'figures',faces,'faces',positions,'positions',pinLinks.size,'indexed terminals',mapped,'linked parts');
})();
