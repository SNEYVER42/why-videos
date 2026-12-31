// Studio > video > Diller: İspanyolca ve Portekizce sesi ekler. Önce studio_dil.js, sonra bu; sesler(1) -> durum: sbitti, sadim. Var olan sesi atlar.
(()=>{const w=window,B='https://raw.githubusercontent.com/SNEYVER42/why-videos/main/shorts/ses/';
let yk,o=HTMLInputElement.prototype.click;HTMLInputElement.prototype.click=function(){if(this.type=='file'&&w.sesAc){yk=this;return}return o.call(this)};
const S=()=>[...document.querySelectorAll('tp-yt-paper-dialog')].filter(gor).find(e=>/ Ses\s/.test(e.innerText.slice(0,40))&&e.querySelector('#publish-button'));
const d=(k,s)=>[...k.querySelectorAll('button')].find(b=>gor(b)&&b.innerText.trim()==s&&!b.disabled&&b.getAttribute('aria-disabled')!='true');
const bir=async(n,k)=>{const h=()=>satir(DL[k]).innerText.trim().split('\n').map(x=>x.trim()).filter(Boolean)[1];
 if(h()!='–')return h();sadim=k+' aç';
 [...satir(DL[k]).querySelectorAll('button')].find(e=>(e.getAttribute('aria-label')||e.innerText).trim()==DL[k]).click();await bek(()=>L()&&L().innerText.trim().startsWith(DL[k]),40000);await uy(1500);
 L().querySelector('#language-details-text-button-audio button').click();const p=await bek(S,40000);if(!p.innerText.trim().startsWith(DL[k]))throw 'yanlış pencere';
 const r=await fetch(`${B}${n}_${k}.m4a`);if(!r.ok)throw 'ses '+r.status;const f=new File([await r.blob()],`short_${n}_${k}.m4a`,{type:'audio/mp4'});
 sadim=k+' dosya';w.sesAc=1;yk=null;d(p,'Dosya Seçin').click();await bek(()=>yk);w.sesAc=0;const t=new DataTransfer();t.items.add(f);yk.files=t.files;yk.dispatchEvent(new Event('change',{bubbles:true}));
 (await bek(()=>S()&&d(S(),'Yayınla'),60000)).click();sadim=k+' yayınla';await bek(()=>!S(),60000);await uy(1500);
 sadim=k+' güncelle';(await bek(()=>d(L(),'Güncelle'),60000)).click();await bek(()=>!L(),90000);await uy(2000);return h()};
w.sesler=async n=>{w.sbitti='';w.sadim='';const c={};for(const k of['es','pt'])try{c[k]=await bir(n,k)}catch(e){sbitti='HATA '+k+' '+sadim+' '+e;return}sbitti='BITTI '+JSON.stringify(c)}})();
