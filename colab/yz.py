"""Wan 2.2 I2V A14B (Apache 2.0) denemesi: Blender'ın ilk karesinden 5 sn'lik klip, Blender'la yan yana.
Colab: python yz.py   |   GitHub denetimi (kart yok): python yz.py dene"""
import sys, os, time, shutil, signal, glob, subprocess as sp, urllib.request, torch
from diffusers import WanImageToVideoPipeline, WanTransformer3DModel, AutoencoderKLWan, UniPCMultistepScheduler
from diffusers.utils import load_image, export_to_video
ANA='Wan-AI/Wan2.2-I2V-A14B-Diffusers'; BF='cbensimon/Wan2.2-I2V-A14B-bf16-Diffusers'
LORA='lightx2v/Wan2.2-Distill-Loras'; L='wan2.2_i2v_A14b_%s_noise_lora_rank64_lightx2v_4step_1022.safetensors'
YER=os.path.dirname(os.path.abspath(__file__)); CIKTI=os.environ.get('CIKTI','/content/yz')
DOGAL=(' Photorealistic wildlife documentary footage, telephoto lens, natural light, real animal weight and muscle motion, '
       'wet fur, real water physics, static camera.')
SAHNE={
 'pusu':(0,'A huge shaggy ground sloth stands in shallow brown water at a jungle river bank, drinking, seen from behind. Suddenly the '
   'long armored back of a large crocodile surges out of the brown water from the right, water splashes, and it clamps its jaws on the '
   'hind leg of the sloth. The sloth lurches and braces itself on the bank, waves spread across the water.'+DOGAL),
 'kurban':(1.2,'A huge shaggy ground sloth walks slowly to the left through shallow brown water along a muddy jungle river bank, heavy '
   'steps on its knuckles, fur swaying, then lowers its head to the water to drink. Rings spread on the water.'+DOGAL)}
OLUMSUZ=('blood, gore, wound, cartoon, 3d render, cgi, plastic, painting, text, subtitles, watermark, blurry, low quality, deformed, '
         'extra legs, extra limbs, fused limbs, duplicate animal, morphing, flicker, camera shake')
ISLER=[('kurban',4),('pusu',4),('pusu',40)]          # önce hızlı ikisi, sonra tam kalite

def zaman(hizli):
    a=dict(prediction_type='flow_prediction',use_flow_sigmas=True,flow_shift=5.0,num_train_timesteps=1000)
    # 4 adımlı model düz Euler adımıyla eğitildi: birinci derece, düzelticisiz
    return UniPCMultistepScheduler(**a,solver_order=1,disable_corrector=[0,1,2,3]) if hizli else UniPCMultistepScheduler(**a)

def lora_oku(k):
    # düşük gürültü dosyasında Wan 2.2'de bulunmayan görsel kolu (add_k, add_v, image_embedder) da var; atılıyor
    return {a:v for a,v in WanImageToVideoPipeline.lora_state_dict(LORA,weight_name=L%k).items() if not any(x in a for x in('.add_k_proj','.add_v_proj','.image_embedder'))}

def lora_tak(p,sd=None):
    y,d=sd or map(lora_oku,('high','low'))
    p.load_lora_weights(y,adapter_name='yuksek'); p.load_lora_weights(d,adapter_name='dusuk',load_into_transformer_2=True)
    p.transformer.set_adapters(['yuksek'],[1.0]); p.transformer_2.set_adapters(['dusuk'],[1.0])

def uret(p,resim,poz,neg,adim,w=1280,h=720,n=81):
    hizli=adim<=8; p.scheduler=zaman(hizli); g=1.0 if hizli else 3.5
    return p(image=resim,prompt_embeds=poz,negative_prompt_embeds=neg,width=w,height=h,num_frames=n,num_inference_steps=adim,
             guidance_scale=g,guidance_scale_2=g,generator=torch.Generator('cpu').manual_seed(42)).frames[0]

def yanyana(ad,adim,yz,cikti,bl):
    f=os.path.join(YER,'..','film','Montserrat.ttf'); d=lambda s:f"drawtext=fontfile='{f}':text='{s}':x=30:y=28:fontsize=34:fontcolor=white:box=1:boxcolor=black@0.5:boxborderw=12"
    o='scale=1280:720:flags=lanczos,setsar=1,fps=24'
    sp.run(['ffmpeg','-y','-loglevel','error','-ss',str(SAHNE[ad][0]),'-i',bl,'-i',yz,'-filter_complex',
      f"[0:v]{o},{d('BLENDER')}[a];[1:v]{o},{d(f'YAPAY ZEKA {adim} ADIM')}[b];[a][b]hstack=shortest=1[v]",'-map','[v]','-an',
      '-c:v','libx264','-crf','17','-pix_fmt','yuv420p',cikti],check=True)

DEPO='ssh://git@ssh.github.com:443/SNEYVER42/why-videos.git'
def g(k,d,a): return sp.run('git '+k,shell=True,cwd=d,capture_output=True,text=True,env=dict(os.environ,GIT_SSH_COMMAND=f'ssh -i {a} -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=accept-new'))
def anahtar(a):
    # oturumda üretilir; yalnız açık kısmı yazdırılır ve bu deponun Deploy keys sayfasına eklenir
    if not os.path.exists(a): os.makedirs(os.path.dirname(a),exist_ok=True); sp.run(['ssh-keygen','-q','-t','ed25519','-N','','-C','colab-yz','-f',a],check=True)
    return open(a+'.pub').read().strip()
def gonder(d,a,uzak=DEPO):
    """Klipleri "yz" dalına yükler; anahtar henüz eklenmediyse False döner, sonraki denemede hepsi birden gider."""
    os.makedirs(d,exist_ok=True)
    if not os.path.exists(d+'/.git'): g('init -q -b yz',d,a); g('config user.name Colab',d,a); g('config user.email noreply@anthropic.com',d,a)
    for y in glob.glob(f'{CIKTI}/*_*.mp4')+glob.glob(f'{CIKTI}/gunluk.txt'):
        if not os.path.basename(y).startswith('bl_'): shutil.copy(y,d)
    g('add -A',d,a); g('commit -q -m klipler',d,a); return g(f'push -q -f {uzak} HEAD:yz',d,a).returncode==0
def eskiyi_durdur():
    # yeniden başlatmada önceki süreç ekran kartını tutmasın
    for p in glob.glob('/proc/[0-9]*/cmdline'):
        try:
            n=int(p.split('/')[2]); k=open(p,'rb').read().split(b'\0')
            if n!=os.getpid() and b'python' in k[0] and any(x.endswith(b'colab/yz.py') for x in k[1:]): os.kill(n,signal.SIGKILL)
        except (OSError,ProcessLookupError): pass

def ana():
    kart=torch.cuda.get_device_properties(0).total_memory/1e9 if torch.cuda.is_available() else 0
    if kart<38: sys.exit(f'DURDU: bu kart yetmez ({kart:.0f} GB). Çalışma zamanı > Çalışma zamanı türünü değiştir > G4 GPU > Kaydet, sonra yeniden ▶')
    eskiyi_durdur(); shutil.rmtree(CIKTI,ignore_errors=True); os.makedirs(CIKTI); t=time.time(); A='/root/.ssh/yz'; D='/content/yzdal'
    def say(s):
        s=f'[{(time.time()-t)/60:.0f} dk] {s}'; print(s,flush=True); open(f'{CIKTI}/gunluk.txt','a').write(s+'\n')
    print('[ANAHTAR] Bu satırı kopyalayıp Claude\'a gönder (gizli değil):\n['+anahtar(A)+']',flush=True)
    say('1/3 Model iniyor (yaklaşık 70 GB)')
    tr={k:WanTransformer3DModel.from_pretrained(BF,subfolder=k,revision='1f424b0c',torch_dtype=torch.bfloat16) for k in('transformer','transformer_2')}
    p=WanImageToVideoPipeline.from_pretrained(ANA,vae=AutoencoderKLWan.from_pretrained(ANA,subfolder='vae',torch_dtype=torch.float32),torch_dtype=torch.bfloat16,**tr)
    say('2/3 Metin okunuyor'); p.text_encoder.to('cuda')
    with torch.no_grad(): yazi={k:p.encode_prompt(v[1],OLUMSUZ,device='cuda') for k,v in SAHNE.items()}
    p.text_encoder=None; torch.cuda.empty_cache(); lora_tak(p)
    if kart>90: p.to('cuda')
    else: p.enable_model_cpu_offload()
    p.vae.enable_tiling(); say('3/3 Klipler üretiliyor'); parca=[]
    for ad,adim in ISLER:
        if adim>8: p.unload_lora_weights()
        z=time.time(); kare=uret(p,load_image(f'{YER}/yz/{ad}.png'),*yazi[ad],adim)
        y=f'{CIKTI}/{ad}_{adim}.mp4'; export_to_video(kare,y,fps=16,quality=9); bl=f'{CIKTI}/bl_{ad}.mp4'
        if not os.path.exists(bl): urllib.request.urlretrieve(f'https://github.com/SNEYVER42/why-videos/releases/download/bolum-1/{ad}.mp4',bl)
        yanyana(ad,adim,y,f'{CIKTI}/yan_{ad}_{adim}.mp4',bl); parca.append(f"file 'yan_{ad}_{adim}.mp4'\n")
        open(f'{CIKTI}/l.txt','w').writelines(parca)
        sp.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i',f'{CIKTI}/l.txt','-c','copy',f'{CIKTI}/s.mp4'],check=True); os.replace(f'{CIKTI}/s.mp4',f'{CIKTI}/karsilastirma.mp4')
        say(f'HAZIR {ad} {adim} adım: {(time.time()-z)/60:.1f} dakikada, en çok {torch.cuda.max_memory_allocated()/1e9:.0f} GB')
        gonder(D,A)
    for _ in range(60):
        if gonder(D,A): say('GitHub\'a yüklendi, sayfayı kapatabilirsin'); return
        time.sleep(20)
    print('DURDU: klipler GitHub\'a yüklenemedi (anahtar eklenmedi)',flush=True)

def dene():
    from huggingface_hub import HfApi
    for r in(ANA,BF,LORA):
        i=HfApi().model_info(r,files_metadata=True); b={}
        for s in i.siblings: k=s.rfilename.split('/')[0]; b[k]=b.get(k,0)+(s.size or 0)/1e9
        print(r,i.sha[:8],(i.card_data or {}).get('license'),{k:round(v,1) for k,v in b.items() if v>.05})
    ayar=WanTransformer3DModel.load_config(BF,subfolder='transformer',revision='1f424b0c')
    with torch.device('meta'): m=WanTransformer3DModel.from_config(ayar)
    adlar={k for k,_ in m.named_modules()}; sd=[]
    for k in('high','low'):
        s=lora_oku(k)
        kok={a.split('transformer.',1)[1].split('.lora')[0] for a in s if '.lora' in a}; print(k,len(s),'yok:',sorted(kok-adlar)[:5]); assert kok and kok<=adlar
        # küçük modele yalnız ilk katmanın ağırlıkları
        sd.append({a:v for a,v in s.items() if '.blocks.' not in a or '.blocks.0.' in a})
    kucuk={**ayar,'num_layers':1}
    tr={k:WanTransformer3DModel.from_config(kucuk).to(torch.bfloat16) for k in('transformer','transformer_2')}
    p=WanImageToVideoPipeline.from_pretrained(ANA,vae=AutoencoderKLWan.from_pretrained(ANA,subfolder='vae',torch_dtype=torch.float32),text_encoder=None,torch_dtype=torch.bfloat16,**tr)
    print('boundary',p.config.boundary_ratio); assert p.config.boundary_ratio==0.9
    lora_tak(p,sd); print('takili',p.transformer.active_adapters(),p.transformer_2.active_adapters()); p.vae.enable_tiling()
    e=torch.randn(1,512,ayar['text_dim'],dtype=torch.bfloat16); os.makedirs(CIKTI,exist_ok=True)
    p.scheduler=zaman(True); p.scheduler.set_timesteps(4); print('adımlar',p.scheduler.timesteps.tolist())
    for ad,adim in(('pusu',4),('pusu',9)):
        if adim>8: p.unload_lora_weights(); assert not getattr(p.transformer,'peft_config',None) and not getattr(p.transformer_2,'peft_config',None)
        k=uret(p,load_image(f'{YER}/yz/{ad}.png'),e,e,adim,160,96,9); y=f'{CIKTI}/{ad}.mp4'; export_to_video(k,y,fps=16,quality=9)
        bl=f'{CIKTI}/bl.mp4'; os.path.exists(bl) or urllib.request.urlretrieve(f'https://github.com/SNEYVER42/why-videos/releases/download/bolum-1/{ad}.mp4',bl)
        yanyana(ad,adim,y,f'{CIKTI}/yan.mp4',bl); print('TAMAM',adim,len(k),os.path.getsize(f'{CIKTI}/yan.mp4'))

dene() if 'dene' in sys.argv else ana()
