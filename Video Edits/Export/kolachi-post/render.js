const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:3});
await p.goto('file://'+__dirname+'/post.html');await p.waitForTimeout(800);
await p.screenshot({path:__dirname+'/kolachi-properties-post'+(process.argv[2]||'')+'.png'});await b.close();})();
