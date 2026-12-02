const {chromium}=require('playwright');const fs=require('fs');
const t=fs.readFileSync('slides.html','utf8');
const slides=[
`<div class="k">HOLIDAY BREAK</div><h1>Off work over the holidays?</h1><p style="margin-top:50px">That's when a lot of our patients schedule surgery.</p><div class="foot">SWIPE →</div>`,
`<h2>Why patients plan around time off</h2><p>Fewer work days to take off<br>Time at home to rest<br>Back to routine in the new year</p><div class="foot">NUVEAU · HOUSTON</div>`,
`<h2>How it works</h2><p><b>1.</b> Book a consultation<br><b>2.</b> Dr. Lee builds your plan, including your recovery time<br><b>3.</b> Pick a surgery date that fits your break</p><div class="foot">NUVEAU · HOUSTON</div>`,
`<div class="k">BREAST · BODY · FACE</div><h1>Start with a <i>consult.</i></h1><p style="margin-top:44px">Board-certified plastic surgeon Dr. Edward Lee, MD, FACS</p><div class="cta">LINK IN BIO TO BOOK</div><div class="foot">@NUVEAUPLASTICSURGERY · @DR.LEE_HTX</div>`];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<slides.length;i++){await p.setContent(t.replace('NUM',`${i+1} / ${slides.length}`).replace('BODY',slides[i]));await p.waitForTimeout(150);await p.screenshot({path:`slide-${i+1}.png`});}
await b.close();})();
