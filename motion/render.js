// node render.js            -> frames for the whole film, then out/video.mp4 (silent) and out/keys.json
// node render.js 3.5 8 ...  -> single stills in out/ for checking
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');
const OUT=process.env.OUT||path.join(__dirname,'out'),FPS=60,N=+(process.env.WORKERS||4);
(async()=>{fs.mkdirSync(OUT+'/f',{recursive:true});const b=await chromium.launch({args:['--allow-file-access-from-files']});
const open=async()=>{const p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('file://'+__dirname+'/film.html#capture');await p.evaluate(()=>READY);return p};
const stills=process.argv.slice(2).map(Number);
if(stills.length){const p=await open();for(const t of stills){await p.evaluate(t=>FILM.render(t),t);await p.screenshot({path:`${OUT}/s_${t.toFixed(2).padStart(5,'0')}.png`})}console.log(await p.evaluate(()=>JSON.stringify(FILM.E)));await b.close();return}
let i=0;const p0=await open(),dur=await p0.evaluate(()=>FILM.DUR),tot=dur*FPS;fs.writeFileSync(OUT+'/keys.json',JSON.stringify(await p0.evaluate(()=>FILM.KEYS)));await p0.close();
await Promise.all(Array.from({length:N},async()=>{const p=await open();while(i<tot){const f=i++;await p.evaluate(t=>FILM.render(t),f/FPS);await p.screenshot({path:`${OUT}/f/${String(f).padStart(5,'0')}.jpg`,type:'jpeg',quality:96})}}));
await b.close();execFileSync('ffmpeg',['-y','-loglevel','error','-framerate',FPS,'-i',OUT+'/f/%05d.jpg','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-color_range','tv','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',OUT+'/video.mp4'])})();
