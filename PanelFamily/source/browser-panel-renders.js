/* Browser-render the six final SVGs at 10 px/mm, with illustrative hardware. */
(async () => {
  const results=[];
  for (const card of document.querySelectorAll('.card')) {
    const svg=card.querySelector('svg.panel').cloneNode(true);
    const [,,width,height]=svg.getAttribute('viewBox').split(' ').map(Number);
    svg.setAttribute('width',String(width*10));svg.setAttribute('height',String(height*10));
    const url=URL.createObjectURL(new Blob([new XMLSerializer().serializeToString(svg)],{type:'image/svg+xml'}));
    const im=new Image();
    try {im.src=url;await im.decode();} finally {URL.revokeObjectURL(url);}
    const canvas=document.createElement('canvas');canvas.width=Math.round(width*10);canvas.height=Math.round(height*10);
    canvas.getContext('2d').drawImage(im,0,0,canvas.width,canvas.height);
    results.push({slug:card.querySelector('h2').textContent.toLowerCase(),png:canvas.toDataURL('image/png')});
  }
  return results;
})()
