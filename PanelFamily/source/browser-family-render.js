/* Run with Orca eval on modularcore-family.html. Returns a PNG data URL.
   This is a material overview rendered from the final SVGs, not a screenshot. */
(async () => {
  const cards = [...document.querySelectorAll('.card')];
  const scale = 4.25, gap = 22;
  const panels = await Promise.all(cards.map(async card => {
    const svg = card.querySelector('svg.panel').cloneNode(true);
    const [,,width,height] = svg.getAttribute('viewBox').split(' ').map(Number);
    svg.setAttribute('width', String(width * scale));
    svg.setAttribute('height', String(height * scale));
    const url = URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)], {type:'image/svg+xml'}));
    const image = new Image();
    try { image.src=url; await image.decode(); }
    finally { URL.revokeObjectURL(url); }
    return {image,width:width*scale,height:height*scale,
      name:card.querySelector('h2').textContent,
      tagline:card.querySelector('header p').textContent,
      format:card.querySelector('header span').textContent,
      info:card.querySelector('footer strong').textContent};
  }));
  const c=document.createElement('canvas');c.width=2050;c.height=800;
  const ctx=c.getContext('2d');ctx.fillStyle='#191c1c';ctx.fillRect(0,0,c.width,c.height);
  ctx.fillStyle='#f0ede3';ctx.font='bold 22px Helvetica';ctx.fillText('MODUL.ARCORE / THE PANEL FAMILY',42,43);
  ctx.fillStyle='#d2ad64';ctx.font='12px Helvetica';ctx.fillText('BLANKS DE DINGUE / TOIL SERIES / REV J1',42,71);
  ctx.textAlign='right';ctx.fillStyle='#b1b2a7';ctx.fillText('JLCPCB / GOLD HATCH / WHITE INK',c.width-42,71);
  ctx.strokeStyle='#494b43';ctx.beginPath();ctx.moveTo(42,91);ctx.lineTo(c.width-42,91);ctx.stroke();
  let x=(c.width-panels.reduce((s,p)=>s+p.width,0)-gap*(panels.length-1))/2;
  for(const p of panels){
    const cx=x+p.width/2;ctx.textAlign='center';ctx.fillStyle='#f0ede3';ctx.font='bold 15px Helvetica';ctx.fillText(p.name,cx,122);
    ctx.fillStyle='#b1b2a7';ctx.font='9px Helvetica';ctx.fillText(p.tagline,cx,141);
    ctx.save();ctx.shadowColor='#080b0acc';ctx.shadowBlur=15;ctx.shadowOffsetY=9;ctx.drawImage(p.image,x,160,p.width,p.height);ctx.restore();
    ctx.fillStyle='#f2c168';ctx.font='11px Helvetica';ctx.fillText(p.format,cx,729);
    ctx.fillStyle='#a6a59c';ctx.font='9px Helvetica';ctx.fillText(p.info,cx,746);
    x+=p.width+gap;
  }
  ctx.textAlign='left';ctx.fillStyle='#858b81';ctx.font='11px Helvetica';ctx.fillText('Final Gerber artwork with illustrative hardware and finishes. Print the 1:1 proofs and verify fit before ordering.',42,782);
  return c.toDataURL('image/png');
})()
