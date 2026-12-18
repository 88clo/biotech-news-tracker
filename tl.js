const {chromium}=require("playwright");
(async()=>{
  const b=await chromium.launch({executablePath:"/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"});
  // DESKTOP fresh load
  const d=await b.newPage({viewport:{width:1400,height:900}});const de=[];d.on("pageerror",e=>de.push(String(e)));d.on("console",m=>{if(m.type()==='error')de.push('console:'+m.text())});
  await d.goto("file:///tmp/live_now.html");await d.waitForTimeout(600);
  const loaded=await d.evaluate(()=>({hasTrack:!!document.querySelector('#track'),trackHtml:(document.querySelector('#track')?.children.length||0),tabs:document.querySelectorAll('.tab').length}));
  console.log("DESKTOP initial load:",JSON.stringify(loaded),"errs:",de.length,de.slice(0,3));
  // MOBILE fresh load
  const m=await b.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true});const me=[];m.on("pageerror",e=>me.push(String(e)));
  await m.goto("file:///tmp/live_now.html");await m.waitForTimeout(600);
  const mobileOk=await m.evaluate(()=>({modes:document.querySelectorAll('.m-mode').length,cards:document.querySelectorAll('.m-card').length}));
  console.log("MOBILE initial load:",JSON.stringify(mobileOk),"errs:",me.length,me.slice(0,3));
  await b.close();
})();
